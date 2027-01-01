# Permissions and privacy

[Back to the README](../README.md)

- [The short version](#the-short-version)
- [What is stored, and where](#what-is-stored-and-where)
- [What goes over the internet](#what-goes-over-the-internet)
- [Permissions](#permissions)
- [Removing your data](#removing-your-data)
- [Sharing a trip](#sharing-a-trip)
- [Reporting a bug](#reporting-a-bug)
- [Counting installs](#counting-installs)

## The short version

- Your trips, tasks and places stay on your phone, unless you share a trip. There is no
  account, email or password.
- Sharing uploads only the trip you share: its title, its tasks and the nicknames of the
  people on it.
- Your location is used on the phone. It is never uploaded unless you turn on **Show me** in
  Trip Mode of a shared trip (from v0.13.17), and no history of it is kept. Roads are downloaded as map squares of one
  degree (about 100 km) from this public repository on GitHub, so GitHub learns at most
  which large squares you need, not where you are in them.
- The app also goes on the internet for map pictures and address searches from OpenStreetMap
  (and, from v0.12.9, places suggested while you type from Photon by komoot, on OpenStreetMap
  data), the road map squares (OpenStreetMap data) from this repository on GitHub, on Android
  the update check and the updates you download from GitHub, a bug report when you send one,
  and a daily count of installs. [What goes over the internet](#what-goes-over-the-internet)
  lists every case, where it goes and what is sent.
- A trip you export is saved where you choose with the phone's Save picker. The app
  uploads nothing and asks for no storage permission.
- There are no ads, no tracking and no automatic crash reporting. A bug report is sent
  only when you write one in **Settings > About and help > Report a bug** and tap **Send** (from v0.12.4).
  From v0.12.11, errors the app runs into are kept on the phone, and the next time it opens
  it offers to send them as a bug report. Nothing is sent unless you send it.
- From v0.12.5 the app counts how many phones have it: a number made for this app, the app
  version and the phone model, with no account and nothing about you or your trips. **Settings > Delete
  all my data** removes it from the server.

## What is stored, and where

Everything is kept in the app's private storage on the phone. Other apps can't read it.

| What | Where |
|---|---|
| Trips and their tasks (title, date, time, how it repeats, colour, status, places, radius, notes, which task waits for which, what is done; on a shared trip also who completed each task and the nicknames of the people on it) | `trips.json`, with a backup copy `trips.json.bak` |
| Frequent places (name and position) | `places.json`, with a backup copy |
| The places the phone is currently watching, and the one position where the phone last reported arriving or leaving | `regions.json`, so the places can be watched again after a restart and the nearest tasks are picked first |
| Which reminders were already shown for the current visit, so a stay does not repeat them | `reminder_log.json` |
| Your nickname and the anonymous sign-in, once you share or join a trip | the app's private settings |
| Your light/dark choice, your language choice, the Trip Mode voice you picked and its language, by car or on foot, whether the app checks for updates, the notification sound you picked, and whether the first-launch setup was already offered | `settings.json` |
| Roads from OpenStreetMap around your trips, for routes and the suggested order. They hold only public map data, nothing about you or your trips | the app's `roads` folder, compressed, under 50 MB; older roads are removed first |
| The newest 10 errors the app could not handle (from v0.12.11), a reminder that failed while the app was closed included (from v0.12.14): what kind of error, its first line and a few lines of where in the app it happened, with quoted text, numbers, ids and emails taken out, so no places, trips or names are kept | `errors.json`; emptied once the errors are sent |
| Why the map last did not load (from v0.13.14): what kind of connection problem, never which part of the map | `map_errors.json`; emptied once it is sent with a bug report |
| A downloaded update (Android), only until Android has installed it | the app's `updates` folder; deleted after the install, and the next time the app opens |

Only that one last position is kept, and it is replaced each time. There is no history of
where you have been. Trip Mode reads your position while it is open to show the distance to
the next stop, and does not save it. The Map tab reads your position and the compass only
while it is on screen, to draw the blue dot and its cone; neither is saved.

## What goes over the internet

| When | Sent to | What is sent |
|---|---|---|
| A map is on screen | `tile.openstreetmap.org` | Requests for the map squares in view (which part of the map, at which zoom). Like any website, the server sees your IP address. |
| You press search in the place picker | `nominatim.openstreetmap.org` | The text you searched for, and a box of about 100 km across, centred on the pin, so nearby results come first. |
| You type three letters or more in the place picker and pause (from v0.12.9) | `photon.komoot.io` (komoot) | The words typed, the language (English or as mapped) and the position of the pin, so nearby places come first. At most one request a second; words asked before are answered from the phone. Like any website, komoot sees your IP address. |
| The app knows where you are and the map squares around you are not on the phone yet; a route or a trip needs squares that are not on the phone; or once a day, to look for a newer list (every 30 days before v0.13.4) | `github.com` (GitHub's download servers), the prerelease `roads` of this public repository | First the list of squares (`squares.json`) and the list of areas to avoid, then, for each square needed, a request for its byte range in one of the large road files. Which byte ranges are asked for tells which one-degree squares (about 100 km) are downloaded. Nothing else about you, your trips or where the route is; like any website, GitHub sees your IP address. Downloads happen only on Wi-Fi when **Download on mobile data** is off. |
| You share or join a trip | the GeoReminder sharing server (Supabase) | See [Sharing a trip](#sharing-a-trip). |
| The sharing server can't be found | your phone's DNS server | A lookup of the name `supabase.co`, to tell whether the phone is offline or the sharing server is asleep. Nothing about you or your trips is sent. |
| The app opens or you come back to it (at most once an hour before v0.13.8), and about every 15 minutes while it is closed (a few times a day before v0.13.8) (Android; before v0.13.10 only while **Check for updates** was on), or you tap **Check again** in **Settings > App updates** | `api.github.com` and, from v0.13.8, `github.com` | A request for the latest release of this public repository. No account, token or anything about you or your trips is sent; like any website, GitHub sees your IP address. |
| You tap **Send** in **Settings > About and help > Report a bug** (from v0.12.4) | the GeoReminder server (Supabase) | See [Reporting a bug](#reporting-a-bug). |
| The app opens, at most once a day and after an update (from v0.12.5) | the GeoReminder server (Supabase) | See [Counting installs](#counting-installs). |
| The app opens or you come back to it, at most twice a day (from v0.13.7), and at once when the server says a holiday is on that the phone has as off (from v0.13.11) | `raw.githubusercontent.com` (GitHub) | A request for the list of holiday looks in this public repository, and for a look's small files when they changed. Nothing about you or your trips is sent; like any website, GitHub sees your IP address. |
| The app opens or you come back to it (from v0.13.7; at most once an hour before v0.13.11) | the GeoReminder server (Supabase) | A request for the days of the holidays, for all countries. It is the same from every phone and does not say where you are: the phone finds its own country, from its last known position and a small file of borders inside the app. Like any website, the server sees your IP address. |
| You tap **Download and install** | `github.com` (GitHub's download servers) | A request for the release's APK file, the same download as from the Releases page. |

A trip file you export goes where you save it, and only that. If you send it to someone,
it holds the trip's title, tasks, places, notes, when each task was done and, for a trip
that was shared, the nicknames of who did each task.

Nothing else leaves the phone. Trips you have not shared and frequent places are never sent
anywhere. Your position is not either, other than the box of the road download above and
**Show me** when you turn it on (see [Sharing a trip](#sharing-a-trip)). Reminders, Trip
Mode, the suggested order and the spoken prompts all work with no connection; routes and
road distances need the roads to be on the phone already, and are straight-line otherwise.

OpenStreetMap's own privacy policy covers the map and search servers:
<https://osmfoundation.org/wiki/Privacy_Policy>. komoot's privacy policy covers Photon:
<https://www.komoot.com/privacy>.

## Permissions

Android lists these on the app's page in **Settings > Apps > GeoReminder > Permissions**.
The ones marked "asked" show a prompt. You can say no to any of them, and the rest of the
app keeps working.

| Permission | Asked? | Why |
|---|---|---|
| **Location: while using the app** | Asked in the reminder setup | Needed before Android allows the next one. Also used by Trip Mode for the distance to the next stop. |
| **Location: all the time** | Asked in the reminder setup | The phone's geofencing needs it to notice you arrive at a task's place while the app is closed. Without it there are no reminders; everything else works. |
| **Camera** (from v0.13.1) | Asked the first time you tap **Scan code** on the Join page | Only to read the QR code of a trip, while that page is open. The pictures are read on your phone and are never saved or sent. Without it, type or paste the code. |
| **Notifications** | Asked in the reminder setup (Android 13 and later) | To show the reminders, arrival and trip-day ones alike, and to say that an app update is out, downloaded or installed. |
| **Ignore battery optimisation** | The setup opens the phone's battery settings | So Android does not hold reminders back for long to save battery. Optional. |
| **Nearby devices** (Bluetooth connect) | Asked in the optional **Connect to your car** step (Android 12 and later) | Only to notice that the phone connected to your car, so the app can offer Trip Mode. It never searches for, finds or connects to devices. Android's own text for this permission mentions finding devices; the app does not do that. |
| **Full-screen alerts** | Not asked; some Android 14+ phones list it under special app access | To open the arrival alert over the lock screen. Without it, the reminder shows as a normal notification and tapping it opens the alert. |
| **Install unknown apps** | Asked the first time you install an update from **Settings > App updates**; Android opens the switch | So the app can hand a downloaded update to Android's installer. Android still asks you to confirm every update. Without it, update by downloading the APK yourself. |
| Internet | Not asked | Map pictures, address search, sharing and the update check (see above). |
| Download without notification | Not asked | So an update downloads through Android's download service without Android's own download notification, which could stay stuck on a percentage. The app shows the progress itself and posts its own notification when the download is ready. |
| Run at start-up | Not asked | To watch the reminder places again, and keep the trip-day reminders, after the phone restarts or the app is updated, without opening the app. |
| Foreground service (location) and keep awake | Not asked | Used briefly by the geofencing when a reminder arrives, so it can be handled before Android stops the app. |
| Bluetooth (Android 11 and older) | Not asked | The older name of "Nearby devices" on those versions. |

**Speak reminders** needs no permission. To decide whether to speak, the app
only asks Android where its sound is going (car or Bluetooth audio, or the phone speaker).
It does not connect to, list or look for devices, and the spoken text is made on the phone
by its own text-to-speech; nothing is sent anywhere.

## Removing your data

- **One trip:** open it, **More options > Delete**. Several trips: on **My trips**, press
  and hold a trip, tick the others, then **Delete selected**. For a trip you share, stop sharing first:
  that removes it from the sharing server.
- **One frequent place:** **Settings > Frequent places**, then delete it.
- **A trip file:** files you exported are yours; delete them in the **Files** app or
  wherever you saved or sent them. Uninstalling the app does not remove them.
- **Everything:** **Settings > Delete all my data** (from v0.12.1). It needs an internet
  connection, because it first removes you from the sharing server: the trips you shared,
  your place on the trips you joined, your name on the tasks you completed there, and your
  nickname. Then it deletes everything the app keeps on the phone (trips, tasks, frequent
  places, reminders, notifications, map squares, settings, saved files and backups) and
  stops all reminders. From v0.12.4 it also deletes the bug reports you sent, with their
  photos and videos, from v0.12.5 it removes this phone from the install count, and from
  v0.12.11 it deletes the saved errors. Offline,
  nothing is deleted. Exported trip files are not touched.
- Or uninstall the app (see [Install](install.md#removing-the-app)): this deletes
  everything on the phone, but not what is on the sharing server.
- From v0.12.13 Android's own backup leaves out all the app's files, in your Google account
  and when you move to a new phone. With an older version, Android may keep a copy in your
  Google account if its backup is on; you control that in the phone's **Settings > Google >
  Backup**.

## Sharing a trip

Sharing (from v0.7.0) is the only feature that sends trip data off the phone, and only for a
trip you choose to share or join.

**Sign-in.** The first time you share or join, the app signs in **anonymously** to the
sharing server and asks for a nickname. No email, phone number or password is asked for.
The anonymous account belongs to this install of the app.

**What is uploaded when you share a trip:**
- the trip's title
- its tasks: title, place (name and position), reminder radius, arrive or leave, notes, which
  task waits for which, and what is done
- the nickname of everyone on the trip, and who shared it

**What is uploaded when you complete a task on a shared trip:** that the task is done, which
participant completed it, and when. A completion made offline is kept on the phone and
uploaded when the connection is back.

**What is uploaded when you add a task or tap "I'm on it"** (from v0.13.17): the new task and who
added it, or which task you are on. The people on the trip see it with your nickname.

**Your position, only with "Show me"** (from v0.13.17). It is off until you turn it on, and nobody
can turn it on for you. While it is on and Trip Mode is on the screen, your place is sent to the
sharing server and the people on the trip see it on their map. Each place replaces the one before,
so there is no history. Turning it off or closing Trip Mode removes it. If the connection is lost,
nobody can see it after 10 minutes, and the server erases it later.

**What is never uploaded:** your other trips, your frequent places, and your position when
**Show me** is off.

**The QR code** (from v0.13.1) holds the address of a page of this repository with the join code
behind a `#`. GeoReminder reads the code from it without opening the page. The phone's own
camera app opens the page: the browser does not send the part behind the `#`, so GitHub, which
hosts the page, sees a visit but not the code.

**Who can see it.** Only the people who joined with the code. The server's rules refuse
anyone who is not on the trip, and live updates are sent only to people on the trip. A code works for 10 minutes, and a trip holds at most 10
people.

**Wrong join codes.** To stop codes from being guessed, the server notes each wrong code
entered: the anonymous user id and the time, never the code itself. Notes more than a day old
are deleted the next time anyone enters a wrong code. **Delete all my data** does not remove
them, because that would reset the limit.

**Stopping.** **Stop sharing** deletes the trip from the server and removes everyone from it.
The trip stays on your phone, and on the others' phones as their own normal trip.

**Old shared trips.** A shared trip that nobody on it opens for 180 days is deleted from the
server in the same way. It stays on the phones that have it. Old data is cleaned up when some
phone reports its daily install count, so it can stay a little longer. The server's nightly
backups keep a deleted trip for up to 30 more days.

**Where.** The sharing server runs on [Supabase](https://supabase.com) (a hosted Postgres
database). Its privacy policy: <https://supabase.com/privacy>.

**Removing it all.** **Settings > Delete all my data** (from v0.12.1) calls the server's
`delete_my_data` function, which deletes the trips you shared, takes you off the trips you
joined, removes your name from the completions you made there and forgets your nickname.
It touches no other user's data. The anonymous sign-in itself holds no name, email or
phone number.

## Reporting a bug

From v0.12.4, **Settings > About and help > Report a bug** lets you tell the GeoReminder team about a
problem. Nothing is sent until you tap **Send**.

- **What is sent:** the text you write (up to 4000 characters), the photos and videos you
  pick (up to 5, each up to 50 MB), the app version, and the phone's Android version,
  maker and model, so the problem can be repeated. Not your location, trips, tasks,
  places or nickname.
- **Where it goes:** the GeoReminder server (Supabase), under the same anonymous sign-in
  as sharing. The photos and videos are kept in private storage, in a folder of their own
  for each user.
- **Who can read it:** only the GeoReminder team. No other user can read a report, and
  the person who sent it can't read it back either.
- **Errors (from v0.12.11):** if the app ran into errors, the next time it opens it asks
  once whether to send them. **Review and send** opens Report a bug with the errors shown
  above your text; you can remove them, and they are sent as part of the report text only
  when you tap **Send**.
- **Why the map did not load (from v0.13.14):** if the map failed to load, Report a bug shows
  the reason above your text, without any place in it. You can remove it, and it is sent only
  when you tap **Send**.
- **Limits:** a phone can send at most 5 reports and 25 files a day. From v0.12.11 the
  server also takes no new files once 800 MB are stored in all, so the free storage it
  runs on is never used up; the report can still be sent without them.
- **How long it is kept:** until the team has dealt with it and deletes it, with its
  files. A report still there after 180 days is deleted the next time the team opens the list
  of reports. **Settings > Delete all my data** also deletes every report you sent and its
  files.
- Pick photos and videos with care: what is in them is sent as it is. Leave out anything
  you do not want the team to see.

## Counting installs

From v0.12.5 the app counts how many phones have it, so the team knows how many people use
it and which versions to keep working.

- **What is sent:** a number made for this app on the phone, the app version, the phone's
  Android version, maker and model, and where the
  app came from (the APK from this repository, or Google Play). Not your location, trips,
  tasks, places or nickname, and no sign-in. The number is not linked to sharing or to bug
  reports.
- **The number:** from v0.13.15, on Android, it is made from the ID Android gives this app, in a
  way that can't be turned back, so nobody can read your phone's own ID from it. It stays the
  same if you clear the app's data or install the app again, so your phone is counted once. A
  factory reset gives a new one. Before v0.13.15, and on an iPhone, it is a random number.
- **When:** when the app opens, at most once a day, and after an update. If it can't be
  sent, nothing is shown and it is sent next time. Development builds are never counted.
- **Where it goes:** the GeoReminder server (Supabase). Only the GeoReminder team can read
  it; the app itself can only add or remove its own number.
- **How long it is kept:** a phone that has not opened the app for 400 days is removed.
- **Removing it:** **Settings > Delete all my data** removes this phone from the server. If
  you keep using the app after that, it is counted again from that day. From
  v0.12.6 there is no separate switch for the count; a phone that turned it off in v0.12.5
  stays off.
