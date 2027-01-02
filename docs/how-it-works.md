# How it works

[Back to the README](../README.md)

A technical overview for readers who want to know what is inside the app. The source code
is in a private repository; this page describes it as of **v0.13.19**.

- [Overview](#overview)
- [Architecture](#architecture)
- [Trips, tasks and their states](#trips-tasks-and-their-states)
- [The waiting rule](#the-waiting-rule)
- [The suggested order](#the-suggested-order)
- [Road routing](#road-routing)
- [Reminders and geofencing](#reminders-and-geofencing)
- [Trip Mode](#trip-mode)
- [Storage](#storage)
- [Map and search](#map-and-search)
- [Sharing a trip](#sharing-a-trip)
- [How releases are built](#how-releases-are-built)

## Overview

| | |
|---|---|
| App | Flutter (Dart), one code base for Android and iOS |
| Android | 7.0 (API 24) or newer, with Google Play services |
| iOS | 14.0 or newer (builds; not released yet) |
| State | Flutter's own `ChangeNotifier`, no state-management package |
| Storage | JSON files in the app's private folder |
| Languages | English and Arabic, with `flutter_localizations` from the Flutter SDK for the right-to-left layout and Material's own texts |
| Map | OpenStreetMap through `flutter_map` |
| Reminders | the operating system's geofencing through `native_geofence`, notifications through `flutter_local_notifications`, time zones through `timezone` |
| Trip Mode | `geolocator` for position, `flutter_tts` for the phone's own text-to-speech; the app's own small `audio_route` plugin (Android `AudioManager`) to tell whether sound goes to car or Bluetooth audio |
| Your position on the map | `geolocator` for position, `flutter_rotation_sensor` for the compass |
| Trip files | `file_picker` for the phone's own Save and Open pickers (Android's Storage Access Framework, the iOS document picker) |
| Sharing | Supabase (`supabase` package): Postgres functions, anonymous sign-in, row-level security, Realtime |

## Architecture

The app is split into layers. Each layer only uses the layers below it.

```mermaid
flowchart TB
  subgraph UI["Screens"]
    S1[Home / trip list]
    S2[Trip details]
    S3[Task form and place picker]
    S4[Map tab]
    S5[Trip Mode]
    S6[Settings and reminder setup]
    S7[Arrival alert]
  end
  subgraph APP["App state"]
    A1[TripsController]
    A2[PlacesController]
    A3[AppState: tab, theme]
  end
  subgraph FEAT["Platform services"]
    R1[GeofenceService]
    R2[Arrival handler and notifier]
    T1[Position, voice, car link]
  end
  subgraph DATA["Data"]
    D1[TripRepository: trips.json]
    D2[PlaceRepository: places.json]
    D3[Address search: Nominatim and Photon]
    D4[Task completion service]
    D5[Map squares: download and store]
  end
  subgraph DOMAIN["Domain: pure Dart, no Flutter"]
    M1[Trip, Task, Place]
    M2[TripStatus]
    M3[DependencyGraph]
    M4[Suggested order]
    M5[RouteProvider: road or straight line]
    M6[Road graph, Dijkstra, A*, directions]
  end
  UI --> APP
  UI --> FEAT
  APP --> DATA
  FEAT --> DATA
  DATA --> DOMAIN
  APP --> DOMAIN
  FEAT --> DOMAIN
```

- **Domain** holds the rules: the models, trip states, the dependency graph and the order
  algorithm. It has no Flutter or platform code, so it is tested with plain unit tests.
- **Data** reads and writes files and talks to the address search and downloads the map squares.
- **Platform services** wrap geofencing, notifications, position, text-to-speech and
  Bluetooth behind small interfaces. The tests replace them with fakes, so no test touches
  real hardware or the network.
- **Screens** never change a file directly; they go through the controllers.

## Trips, tasks and their states

A **trip** has a title, a date, a status and a list of tasks. A **task** has a title, a
place (name, latitude, longitude), a reminder radius of 50 to 500 m, a trigger (arrive,
leave or both), an optional note, the ids of the tasks it waits for, and whether it is done.

A trip's status follows a small state machine. Any other move, including a move to the same
status, is refused.

```mermaid
stateDiagram-v2
  [*] --> planned
  planned --> active: start (Trip Mode)
  active --> paused: Pause trip
  paused --> active: Resume trip
  planned --> finished: Finish trip
  active --> finished: Finish trip
  paused --> finished: Finish trip
  finished --> [*]
```

- **Finished is final.** A finished trip can't change. The app refuses to complete a task
  of a finished trip from anywhere, including an old notification.
- **Completing a task** is kept, with one exception: on a trip that is only yours, a 5-second
  **Undo** right after completing puts the task back to do. A shared trip has no Undo,
  since the others already see the completion.
- **Started early.** A trip planned for a later day can't have tasks completed until it is
  started. Every way to complete or finish it first asks "Start this trip early?", and the
  app refuses it otherwise. A repeating trip started early counts for that day.
- **Away from the place.** Completing a task while the last position fix is outside its
  radius, or with no position, asks first. Inside the radius nothing is asked.
- The home screen groups trips by status and date: **Active** (started, or planned for today
  or earlier), **Upcoming** (planned for a later day) and **History** (finished).

## Repeating trips and trip-day reminders

- A trip has a date, an optional time of day, and an optional **repeat rule**: daily, weekly
  on a set of weekdays, or monthly, every 1 to 99, until an optional end date. Monthly
  repeats clamp to the last day of shorter months, and leap years are handled.
- The next day of a repeat is calculated from the rule, never stored as a list, so the
  Calendar can show any month.
- **Finishing a repeating trip** writes a finished copy to History and moves the trip itself
  to its next day with its tasks reset, so its id stays the same.
- **Trip-day reminders** are scheduled notifications, in the phone's time zone, at the
  trip's time or 8:00: the next three days of each repeating trip, up to a fixed total,
  soonest first. They are planned again whenever the trips change or the app starts or comes
  back, and only the ones that changed are cancelled or added. They use Android's inexact
  alarms, so no extra permission is needed; the price is that one can come a few minutes
  late on an idle phone.
- **Notification sound** (Android, from v0.13.2). Android fixes the sound of a notification
  channel when the channel is made, so each sound has its own channel. Picking another sound
  makes the new channel, removes the old one and schedules the trip-day reminders again.

## The waiting rule

Tasks in a trip form a **directed graph**: an edge from B to A means "B waits for A".

- A task is **ready** when it is not done and every task it waits for is done.
- It is **locked** (blocked) when at least one of them is not done.
- A task that waits for a task no longer in the trip stays locked and is reported as
  "Waits for a task that is missing".
- **No cycles.** Before a prerequisite is added, the graph checks whether the new edge would
  let a task reach itself (directly or through others). The task form doesn't offer those
  choices and says how many were left out.
- **The rule is enforced where a task is completed**, not only in the screens. Completing a
  locked task is refused by the completion service, whether it comes from the trip screen, a
  notification, the arrival alert, Trip Mode or the Map tab. For shared trips the sharing
  server enforces the same rule again in its own `complete_task` function.

## The suggested order

The order is a **greedy nearest-neighbour** search over the tasks not done yet, constrained
by the waiting rule:

1. If the phone's position is known, start there. Otherwise try **each ready task as the
   first stop** and run the steps below for each one.
2. From the current stop, go to the **nearest task that can be done next**: one whose
   prerequisites are all done or already placed earlier in the order.
3. Repeat until no task is left. Tasks that wait for a missing task go last.
4. Without a starting position, keep the candidate with the **shortest total distance**.
   Ties keep the trip's own order.

Distances come through a `RouteProvider` interface. Since v0.11 it is the **road distance**
matrix described in [Road routing](#road-routing); pairs with no road distance, and trips
with no road data, fall back to the **straight-line (Haversine) distance**. The note under
the order says which. The app shows **distances only**; it never estimates a time, an
arrival time or a trip duration.

The user sees the order with each step's distance and chooses **Use this order** or
**Keep my order**. The app never reorders a trip by itself.

## Road routing

The app does its own routing on the phone, with no routing service or package. Roads come
from OpenStreetMap, built into map squares hosted free on this repository; the search is the
app's own Dijkstra and A*. Since v0.11.6 the squares are the only source of roads: the app no
longer asks the Overpass servers.

**Map squares.** The world is cut into squares of one degree by one degree, each named after
its south-west corner (`n31e035` holds latitudes 31 to 32 and longitudes 35 to 36). Each
square has up to two files in the app's own binary road format, cut into sections so a
route reads only the sections it needs:

- `main`: motorways, trunk, primary and secondary roads, for the long middle of a route;
- `all`: every road, for the streets near each place.

A road crossing squares is kept whole in each, so a route never ends at a square's edge.

**The world build.** A workflow in this repository builds the squares from OpenStreetMap
once a month, on the 4th: it deals Geofabrik's regional extracts into slices, and each
slice keeps the roads and turn restrictions of its regions with `osmium` and cuts them into
pieces, one per square. One job then joins the pieces into squares, a road shared by
regions kept once, and packs the squares into a few bundles of at most 1 GiB (`roads-<date>-all-01.bin`, `...-main-01.bin`).
The bundles and `squares.json`, which lists each square's files with their size, SHA-256
checksum and place in a bundle, are published on the prerelease
[`roads`](https://github.com/methan6427/GeoReminder/releases/tag/roads). A GitHub release is
free, with no limit on downloads, and a bundle can be read by byte range, so the app
downloads only the bytes of the squares it needs.

**Which squares.** The app reads `squares.json` first, then:

- around the user, in the background as they move: every road within 250 km, nearest
  first, up to 100 MB (the square the user is in is always kept whole). Before v0.13.16 it was
  the main roads within 250 km and every road within 50 km, up to 50 MB;
- for a route or a trip's distances: every road near each place, and the main roads along
  the way between places far apart (within a fifth of each leg's length of its straight
  line). Since v0.13.3, when there is no route that way, the main roads up to 120 km to each
  side are tried too, because the open way over a border is often far from the straight line.
  A route that would need too many main-road files counts as too large and its
  distances stay straight-line;
- for a task far away, the squares of its area once the user agrees (asked once per area),
  kept while a task there is still to do.

Downloads follow the mobile data rule in Settings (Wi-Fi only, or mobile data too).

**Square store.** The squares are kept in the app's support folder, each file checked
against its checksum and replaced in one move, so a route reading the old file is not
disturbed. Since v0.13.4 the app looks for a new `squares.json` once a day (every 30 days
before). It sends the tag of the list it has, so an unchanged list is not downloaded again.
When the list changed, the stored squares are checked against it. A square that changed or is
damaged is downloaded again, and the old one is used until then. If a road file is no longer
on the server, the list is fetched again and the download tried once more. Since v0.12.14 a changed
square stays even when its replacement can't be downloaded, and the app tries again the next
time it checks its squares. Above 300 MB the squares
used least recently are deleted, never those around the user or those of a planned task's
place. Once squares are in use, the old road tiles and road packs of earlier versions are
deleted, and nothing else.

**Turn restrictions.** OpenStreetMap's "no left turn", "no U-turn", "only straight on" and
similar signs for cars are kept in the squares, as a block after each section's roads, so
older files still read. A car search keeps a separate state for each way of arriving at a
node with a restriction, so no route makes a forbidden turn. Routes on foot ignore them.

**Road cost.** Each road keeps its OpenStreetMap type. A route pays each metre times a
weight for its kind of road (at least 1; bigger roads weigh less by car, footways and quiet
streets less on foot) and, by car, 25 m for a turn at a junction and 60 m for a sharp one.
So a route keeps to main roads instead of winding through alleys, and of two routes about
as long the one with fewer turns wins. The cost only chooses the route: the distance shown
is always its real length. Since no weight is below 1, the straight line still never
overestimates, which A* relies on.

**Areas to avoid.** Routes and distances can leave out every road piece inside an area to
avoid or within its safety distance, by car and on foot. When the only way goes through
one there is no route, and the note says so. The areas are outlines only, with no names,
never drawn on the map, and come from a small file beside `squares.json`, so they change
without an app update. Since v0.12.10 they are always used, with no switch to turn them
off.
v0.11.6 brought the engine; since December 2026 the areas are sent over the air:

- **What they are.** The Israeli settlements in the West Bank, so that routes keep to the
  roads Palestinians use, with a safety distance of 500 m around each.
- **Where they come from.** Which places are settlements comes from
  [Wikidata](https://www.wikidata.org) (CC0); their outlines come from OpenStreetMap
  (© OpenStreetMap contributors, ODbL). A settlement with no outline mapped gets a circle
  of 250 m around its point. East Jerusalem neighbourhoods are left out, since inside the
  city they cannot be avoided without leaving no route at all.
- **Palestinian villages stay reachable.** Where a safety distance would reach within
  300 m of a Palestinian town or village, it is cut back there, so the roads into the
  village stay open.
- **A checkpoint is not a settlement.** The main roads through the Za'atara and Huwwara
  checkpoints stay open, although settlements stand within 500 m of them. The settlements
  themselves, and 100 m around them, stay closed there too.
- **How it is built.** The workflow
  [`avoid-areas.yml`](../.github/workflows/avoid-areas.yml) runs every Monday: it reads
  the Geofabrik extract of the region and the Wikidata list
  ([`avoid-settlements.rq`](../scripts/avoid-settlements.rq)), builds `avoid.json` with
  [`build_avoid_areas.py`](../scripts/build_avoid_areas.py), and puts it on the release
  `roads`. Phones look for a new file every 12 hours.
- **Small streets round a settlement.** On a long trip only the main roads are used between
  the two ends. Since v0.13.3 every road is used around the places where the usual route
  would pass a settlement, because the way round is often a village street. Nothing more is
  downloaded for this.
- **The cost.** Some trips get longer, and a few have no route at all at 500 m (for
  example Jericho to Ramallah); the note then says so instead of routing through.

**Graph.** The tiles become one graph: road nodes, and arcs weighted by their length in
metres (Haversine). Each arc has flags for car and foot. Motorways are car only; footways,
paths, steps, pedestrian streets and cycleways are foot only. One-way streets are one-way
by car and two-way on foot.

**Snapping.** A place or the user's position is joined to the nearest point on a road the
travel mode may use, within 250 m, adding a node where it meets the road between two
nodes. A road distance includes the short legs from the point to its road and back, so it
is never shorter than the straight line.

Since v0.13.3 a place or a start further from a road than that, up to 50 km, still gets a
route: by road to the nearest one that leads there, and on in a straight line. The straight
part is drawn dashed, has its own step in the directions, and the note gives its length:
"248 km by road, then 1 km with no road".

**Searches.**

- **Distance matrix (suggested order).** One Dijkstra search with a binary heap from each
  stop, stopping once every other stop is settled: n searches for n points. One-way streets
  make the matrix asymmetric. The greedy order above runs on it unchanged.
- **Route to one task (map and Trip Mode).** A*, with the straight-line distance as the
  heuristic, which never overestimates a road distance, so the route found is the shortest.
  Tests check A* against Dijkstra on random graphs and on one-way streets.

**Directions.** The route's nodes are grouped by street. At each change of street the turn
angle gives "Turn left", "Turn right" or "Continue"; the last step is "Reach" the task.
Since v0.12.2 a roundabout (`junction=roundabout`, or a closed one-way ring) is one step
with the exit to take, counted from the roads leaving the ring: "At the roundabout, take
the 2nd exit onto Main Street". A one-way block of streets is not taken for a roundabout.
Street names use `name:ar` or `name:en` in the app's language when the map has them.
Trip Mode and Navigate speak each turn twice, measured along the route: ahead of it (300 m
by car, 60 m on foot) and at it (60 m by car, 20 m on foot). The next turn takes over only
once the user is 10 m past the current one. A turn already said is not said again for the
same task, even after a new route.

**Following the user.** While the user is on the route, the line starts at their nearest
point on it and its length only goes down. More than 50 m off the route (500 m on a part
with no road), a new route is searched from where they are, at most every 10 s. By car the
search knows the way the user is going: the first road piece pointing more than 120° away
from it costs 1000 m extra in A*, so the new route goes on ahead unless turning round saves
more than 1 km. The extra cost never counts in the length shown. On foot turning round costs
nothing.

**Status.** Every result says whether it is by road, or why not: offline with no saved
roads, area too large, download failed, no road data, no route between the points, or only
through an area to avoid. The
UI shows the straight-line distance in those cases, as a dashed line on the map.

## Reminders and geofencing

The app does not track your position itself. It hands a list of circles (**regions**) to the
operating system's geofencing (Android's Play services `GeofencingClient`, iOS's
`CLLocationManager`), and the system wakes the app when the phone enters or leaves one, even
when the app is closed.

**Which regions.** One region per task that is not done, in trips that are not finished.
The phone allows a limited number per app (**Android 100, iOS 20**), so they are ranked:

1. ready tasks of active trips
2. locked tasks of active trips (arriving there says what to do first)
3. tasks of paused trips (arriving there reminds you to resume)
4. tasks of trips planned for a later day (watched early so they work from the first moment
   of their day; until then an arrival says nothing)

Within each group the nearest come first, measured from the last position the system
reported. When there are more tasks than the limit, the farthest of the last group are left
out.

**Keeping them in line.** The region list is recalculated whenever trips change, after the
reminder setup and when the app comes back to the screen. Only the difference is sent to the
system (removals first, so additions fit under the limit). The list is saved in
`regions.json` and registered again after a reboot or an app update, even if the app is not
opened.

**From event to reminder.**

```mermaid
sequenceDiagram
  participant OS as OS geofencing
  participant H as Arrival handler (background)
  participant L as reminder_log.json
  participant N as Notifications
  OS->>H: enter / exit region (trip id, task id)
  H->>H: load trips; is the trip remindable now?<br/>does the task's trigger match?
  H->>L: shown before for this visit?
  alt new
    H->>N: "You arrived at Pharmacy" or "Locked: complete X first"<br/>or "Don't forget your trip" (paused)
  end
  N-->>H: Complete / Later / tap
  H->>H: Complete goes through the completion service<br/>(waiting rule, finished-trip rule)
```

- Each visit reminds once. Leaving clears it, so coming back reminds again.
- From v0.13.19 a reminder on leaving comes only after the phone was at the place. If the arrival
  was missed, it still comes when the phone is near the place or its position is not known.
- A paused trip gives one "Don't forget your trip" reminder per arrival, even when several of
  its places are close together.
- Tapping the reminder opens a full-screen alert, over the lock screen on Android when the
  system allows it.

## Trip Mode

Trip Mode reads the phone's position with `geolocator` while it is open and shows the
**next stop**: the first task that can be done now in the suggested order, with its
straight-line distance. Under it, a small map shows the road route to the stop, its length
and the next turn (see [Road routing](#road-routing)). The map follows the user at zoom
17.5, turned so their direction points up (`MapController.rotate` with minus the heading)
and with them a quarter of the map below the middle. The direction comes from the GPS course while moving at 1.5 m/s or more, from the
first position on (since v0.12.7), and otherwise from the last two positions at least 5 m
apart. Until a direction is known the arrow follows the compass and the map stays north up.
Navigate also uses the GPS course while moving and keeps the map's turn when stopped; it
moves the map only for a new position, not for each compass reading. The Map tab starts
from the phone's last known position, and after the my-location button it follows the user
until the map is dragged. Completing or pausing shows at once, before the save ends, and is
undone if the save fails. If the position stream ends with an error, Trip Mode
starts it again after 3 s, then waiting longer each time, up to 30 s. Spoken prompts use the phone's own text-to-speech engine; no voice
data is bundled or sent anywhere. One voice is picked for both languages, and prompts and
spoken arrival reminders use its language (`voiceLanguage` in `settings.json`); with none
picked, the app's language and the engine's default voice for it. A sentence is cut where
its letters change script (Arabic or not), and each part is spoken in its own language, so
an Arabic task name in an English sentence is said by an Arabic voice (since v0.12.7).
Since v0.12.8 that part uses the offered voice of the other language with the gender of the
picked voice, so a female English voice goes with the female Arabic one; with no voice
picked, both languages use the engine's default voices. On entering a stop's
radius Trip Mode says once how far it is; within 50 m it says the user is there. Two voices per
language are offered, out of the installed voices that need no network: a male one and a
female one. Android does not report a voice's gender, so the app keeps a short list of
Google's voice codes for each gender, best first; they were sorted by recording each voice and
measuring its pitch (about 130 to 140 Hz for the male voices, 200 to 230 Hz for the female
ones). The best installed voice of each gender is offered. Another engine's voices have no
known gender, so the first two by name are offered there. A saved voice that is no longer
offered falls back to the default.

**Spoken arrivals.** With **Speak reminders** on, the geofence handler (which
runs with the app closed too) asks Android's `AudioManager` whether a Bluetooth audio
output (A2DP, SCO, or on Android 12+ a BLE headset or speaker) is connected. If so, each
arrival it has just shown is also spoken, once per visit, in the app's language with the
picked voice. The check needs no permission and never connects to or looks for devices.
Since v0.12.7, with **Only in the car** off the arrival is spoken on the phone speaker too.
On leaving, or on iOS (which does not tell an app where its sound goes), nothing is spoken.
The Map tab speaks the next turn of the route to the chosen task while the user moves,
unless Navigate or Trip Mode is open.

The car is noticed through Bluetooth connection events: a connected device whose class is
car audio or hands-free counts as the car. The app never scans for devices. When the car
connects and a trip is under way (or planned for today) with a task left, the app offers
Trip Mode once per trip while it runs.

## Storage

Everything is stored as JSON in the app's private documents folder.

| File | Contents | Format id |
|---|---|---|
| `trips.json` | all trips and tasks | `georeminder.trips`, version 1 |
| `places.json` | frequent places | `georeminder.places`, version 1 |
| `regions.json` | regions registered with the system, last reported position | |
| `reminder_log.json` | reminders already shown for the current visit | |
| `settings.json` | light/dark choice, language, the Trip Mode voice and its language, by car or on foot, first-launch setup offered | `georeminder-settings`, version 1 |

**Safe saves.** A save writes `trips.json.tmp`, moves the current file to `trips.json.bak`,
then moves the new file into place. A crash at any step leaves either the old or the new
trips readable. Loading falls back to the backup when the main file is missing or damaged,
and a damaged file is kept aside instead of being overwritten. Saves are queued, so two
never interleave.

**Unknown fields are kept.** The JSON reader keeps fields it does not know, so a file written
by a newer version is not stripped by an older one.

**Trip files.** Export writes a `.georeminder` file: JSON with the format id
`georeminder.tripfile`, a version number, the export time and a list of trips, each in the
same form as in `trips.json`. The app writes one trip per file and reads files with several.

- The phone's own pickers hand the app only the file the user chose, so no storage
  permission is needed and nothing is uploaded.
- Import reads the whole file first and checks it, waiting rules included. A file that is
  not a trip file, is damaged, or has a higher version than the app knows is refused, and
  nothing is added. Each format version has an upgrade step to the next, so files from
  older versions keep importing.
- Every imported trip and its tasks get new ids, made the same way as for a trip created on
  the phone, and what each task waits for is moved to the new ids. So importing a file twice
  gives two trips, the trip that was there is not touched, and the sharing server, which
  needs ids in its own format, accepts an imported trip (v0.10.8 and newer).
- An imported trip belongs to the phone that imports it: its sharing link is dropped, and
  the nicknames of who did what are kept.

## Map and search

- Map squares come from `tile.openstreetmap.org`, loaded only for the area on screen, with
  the attribution always shown, following the OpenStreetMap tile usage policy.
- Since v0.12.2 squares the phone has already shown stay on the screen offline, even when
  they are out of date; online, out-of-date squares are fetched again. Only the tile
  server's name is looked up to tell whether the phone is online. Trip Mode loads two
  rings of squares past the edges of its map.
- Since v0.12.11, when squares fail to download, the map shows a notice in English or
  Arabic, keeps the squares it has, retries every 20 seconds and clears the notice once a
  square loads. The Map tab and place picker offline banners also clear once squares load.
- Since v0.13.14 all maps in the app share at most 6 connections to the map server. Before,
  each map opened its own, over a hundred at once in Trip Mode, and on slow mobile data they
  blocked each other. The square nearest to the middle of the screen loads first, a waiting
  square that left the map is not fetched, and a connection on which nothing comes any more, as
  after going from Wi-Fi to mobile data, is replaced. Squares are never downloaded ahead along
  a route: the OpenStreetMap tile policy does not allow it.
- Since v0.13.16, when a square fails or takes longer than a second, the app draws the map itself
  from the road data on the phone: the roads by their kind and the street names, in the light
  and the dark look, under the usual squares. It covers the 250 km around the user, on every map
  in the app. It has no buildings, shops, town names or water. Two seconds after the
  connection comes back the squares still missing are asked for again.
- Address search uses Nominatim, following its usage policy: it runs only when the user
  presses search, at most one request per second, with an identifying User-Agent, and
  repeated searches are answered from memory.
- Since v0.12.9 the place picker suggests places while the user types. Saved places that
  match by name or address show at once, offline. From three letters, after a 450 ms
  pause, the words go to Photon (`photon.komoot.io`, komoot's free geocoder on OpenStreetMap
  data, which matches the start of words): at most one request per second app-wide, only
  the newest words, an identifying User-Agent and a memory of the last 100 answers. Arabic
  asks for the names as mapped. The address leaves out the county (only "Area A" or "Area
  B" here) and any regional council, which OpenStreetMap's boundaries put over Palestinian
  towns such as Birzeit. A failed suggestion shows nothing; Search still uses Nominatim.
- Roads for routing come from the app's own road map squares on this repository's
  `roads` release, separately from the map pictures; see [Road routing](#road-routing).
- **Navigate** opens the app's own navigation screen, which follows the user along the road route and speaks the next turn.

## Sharing a trip

Sharing arrived in v0.7.0, and doing a shared trip together in v0.8.0. The server side is a
Supabase project (Postgres, anonymous auth, row-level security, Realtime), kept as SQL
migrations with automated SQL tests in the backend repository.

- **Identity:** anonymous sign-in plus a nickname. No email, phone or password. The session
  is kept on the phone, so the same anonymous user comes back after a restart.
- **Server functions:** the app does not write the tables directly; it calls Postgres
  functions to share a trip, make a new code, join, read the trip and its participants,
  complete a task (`complete_task`) and stop sharing.
- **Codes:** 6 characters, valid **10 minutes**, one active code per trip. At most **10
  people** per trip. Since 24 December 2026 the codes come from the server's secure random
  source, so one can't be worked out from earlier ones.
- **Limits per user (December 2026):** after 10 wrong codes in 10 minutes, or 50 in 24 hours,
  joining answers `TOO_MANY_TRIES`, even for a right code. Each wrong try is stored with the
  user id and the time, never the code, in a table app users can't read. Sharing answers
  `TOO_MANY_TRIPS` at 50 shared trips or more than 10 MB of tasks. The app has its own
  message for both since v0.12.12.
- **Checks on the server:** sharing refuses a trip with a dependency cycle or a task that
  waits for a missing one, and limits the size of what one call can store. `complete_task`
  enforces the waiting rule and answers `BLOCKED` for a locked task. Only the owner can make
  a new code or stop sharing.
- **Row-level security:** a user who is not on a trip can't read or change it.
- **Errors:** each server error code maps to its own message in the app (wrong or expired
  code, full trip, offline, sharing still starting, sharing stopped elsewhere).
- **Asleep or offline:** a free Supabase project is paused after a week without use, and its
  address then stops resolving, which looks like having no internet. When the server's name
  does not resolve, the app looks up `supabase.co` (a name lookup only, nothing else is
  sent): if that resolves, the phone is online and the app says sharing is starting
  instead of "You're offline". To keep the project awake, a scheduled job in this
  repository reads the database once a day, on GitHub's own machines.
- **Editing:** the tasks of a shared trip can't be changed on any phone, so the copies can't drift
  apart. From v0.13.17 tasks can be added: by the owner, and by the others when the owner allows it.
  Stopping sharing deletes the trip on the server; the owner's phone keeps it as a normal trip.
- **Deleting all data:** `delete_my_data` (security definer, for the caller only) deletes
  the caller's own shared trips, removes them from other trips, clears their name from the
  completions they made there (the tasks stay completed) and forgets the nickname. The app
  runs it first and only then clears the phone step by step (trips, places, geofences and
  alarms, map squares, settings, files and backups); a failed step on the phone does not
  stop the others. Offline, nothing is deleted.
- **Completing:** a completion on a shared trip is saved on the phone first, then sent with
  `complete_task`. If two people complete the same task, the server keeps the first
  completion and every phone shows that one.
- **Live updates:** while the app runs, each shared trip that isn't finished listens on
  Supabase Realtime: one channel for task changes and a separate one for new participants,
  both filtered to that trip. Row-level security applies to Realtime too, so only people on
  the trip receive its changes. The channels connect only after the signed-in session is
  restored, and a problem on the participants channel never stops task updates.
- **Catching up:** when the app starts, comes back to the front, reconnects, or a trip is
  opened, it reads the whole trip from the server and applies what it missed.
- **Offline queue:** a completion that can't be sent stays queued in the phone's storage and
  is sent at the next sync, including after a restart. Prerequisites are sent before the
  tasks that wait for them.
- **Who completed what:** each task keeps the user id of whoever completed it. The phone
  keeps the nicknames of the trip's participants in the trip file, saved before applying
  new completions, so a card can say "Done by Adam" and Trip Mode can announce it. The
  nicknames are never uploaded with the trip and stay after sharing stops.
- **Sharing stopped:** when the server answers that the trip no longer exists, a member's
  phone turns it into a normal local trip and keeps its completions.
- **Who is on a task (v0.13.17):** the server keeps one person per task and refuses a second one. It
  also refuses a completion by anyone else.
- **Show me (v0.13.17):** a position is uploaded only while the person turned it on and Trip Mode is
  on the screen. The server keeps one row per person, replaced each time, and only people on the
  trip can read it. It is not returned once it is 10 minutes old.

## How releases are built

Every release in this repository is built automatically:

1. Each change to the app goes through automated checks: formatting, static analysis and
   the full test suite (2791 tests at v0.13.19, with golden images of the main screens and
   an end-to-end test).
2. When a version is merged, the pipeline builds the Android APK and publishes a release
   with its notes in the private source repository.
3. A scheduled job in this repository copies each new release here, with the same notes,
   the APK and its SHA-256 checksum.

Since v0.12.13 the job that signs the release runs on a machine of its own that no other job
uses, and a release build without the signing key stops. The main flow (welcome, new trip,
place, task, Trip Mode, task done) also has a test that runs the real app on an Android
emulator; it is run by hand before a release.

**Old data (v0.12.13).** The server notes when a shared trip was last opened, at most once a
day. When a phone registers its install, the server also deletes shared trips not opened for
180 days, installs not seen for 400 days and notes of wrong codes older than a day.

**Google Play build (v0.12.3).** One build switch (`--dart-define=PLAY_STORE=true`) makes
the Google Play version from the same code. It leaves out the built-in updater, the
full-screen alerts over the lock screen and Android's prompt to skip battery optimisation,
and a second Android manifest removes their permissions. The APKs here are built with the
switch off. The app runs on Android 7.0 and later and targets Android 16.

**Bug reports (v0.12.4).** **Settings > About and help > Report a bug** signs in anonymously like sharing,
uploads each photo or video to a private Supabase Storage bucket as
`<user id>/<report id>-<n>.<ext>`, then calls one server function that stores the report
with the paths of its files. The app makes the report id, so a retry after a lost answer
replaces the same files and stores the report once. Storage rules let each user write,
read and delete only in their own folder; the bucket takes only photos and videos of the
types the app sends, up to 50 MB; and the server refuses more than 5 files a report, 25
uploads or 5 reports a day.
No user can read the reports table: only the developers' portal, on its server, reads it.
Delete all my data removes the user's folder through the Storage API, then their reports.
Since v0.12.11 the upload rule also refuses every new file once 800 MB are stored in the
whole project, counted by a server function app users cannot call, so anonymous sign-ins
can't fill the free 1 GB. A refused file shows a message that the server takes no more
files right now, and the report can be sent without them.

**Error log (v0.12.11).** Errors the app does not catch are written to `errors.json`: the
newest 10, each with its kind, first line and a few lines of where it happened, after
quoted text, numbers, ids and emails are removed. On the next start the app offers once to
send them; Review and send opens Report a bug with the text filled in, and the file is
emptied once the report is sent. Delete all my data deletes it. Since v0.12.14 it also holds
a reminder that failed while the app was closed.

**Install count (v0.12.5).** After the welcome, the app takes its install id and keeps it in
`install.json`. Since v0.13.15, on Android, the id is a one-way hash (SHA-256) of the id Android
gives this app, so it stays the same after the app's data is cleared and the phone is counted
once. The Android id itself never leaves the phone. A phone counted before under a random id is
moved to the new one by `move_install`, with its first day kept. An iPhone keeps a random id.
When the app opens, at most once a UTC day and after an update, it calls
the server function `register_install` with the id, the app version, the phone description
and the channel (GitHub, Google Play or iPhone), with no sign-in. Emulators are
not counted. The function adds the id the first time and otherwise moves its last-seen time on, counting each new day once; new
ids are capped at 100 an hour and 500 a day for the whole project, since the public key is
in every APK.
No client can read the table: only the developers' portal, on its server, reads it. Delete
all my data calls `forget_install` with the id. From v0.12.6 there is no Settings switch;
the saved setting is kept, so a phone that turned the count off in v0.12.5 stays off. Debug
builds never count.

Since v0.10.5 every APK is signed with one release key, kept as a secret of the build
pipeline. The pipeline stops if the key is missing, and checks that the built APK's
certificate is the recorded one before it publishes.

**Updates from the app (Android).** The app asks
`api.github.com/repos/methan6427/GeoReminder/releases/latest` for the newest release (no
token; nothing about the user is sent) and compares its version with the installed one. To
update, it has Android's `DownloadManager` download the release's
`georeminder-v<version>.apk` into the app's own external files folder. The download runs in
Android's download service, so it goes on, and resumes after a dropped connection, while the
app is in the background or closed. The app keeps the download's id and, when it opens
again, follows the same download instead of starting a new one. Android's own download
notification is turned off; when the download ends with the app away, a small receiver posts
the app's own "downloaded, tap to install" notification. Once the size matches and,
since v0.12.14, the file's SHA-256 is the one GitHub lists for the release, the app hands
the APK to Android's `PackageInstaller`, only while the app is on screen, because Android
does not let an app in the background open the confirm screen. Android asks the user to
confirm and checks that the new APK is signed with the same key. When the new version
starts, a receiver for `MY_PACKAGE_REPLACED` posts "updated to version …" and deletes the
download; any leftover is deleted the next time the app opens.

Since v0.13.6 the app also asks when it comes back to the front, if the last answer is over an
hour old or the last check failed, and says the same version at most once in 24 hours while it
stays in memory.

Since v0.13.2 a periodic `JobScheduler` job makes the same request while the app is closed, and
posts one notification for each new version, not between 22:00 and 8:00. Since v0.13.6 its
period is 6 hours (24 before); a check that fails, or that falls while the app is on screen, is
retried, and a version counts as said only when notifications are allowed for the app.
From v0.13.8 the period is 15 minutes. From v0.13.13 an inexact alarm that is allowed while the
phone sleeps makes the same check, because Android holds jobs back then. In deep sleep the app has
a connection only when its battery use is unrestricted.
Before v0.13.10 a **Check for updates** switch could cancel the job, and also the notice in the
app; from v0.13.10 there is no switch and a new version is always said. A build for Google Play will leave this out,
because Play updates the app itself.
