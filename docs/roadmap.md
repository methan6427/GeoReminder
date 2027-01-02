# Versions and roadmap

[Back to the README](../README.md)

GeoReminder is built in sprints. Each sprint adds one area of the app and ends with a version
numbered `v0.<sprint>.<fix>`. The full notes of every version, with its APK, are on the
[Releases](https://github.com/methan6427/GeoReminder/releases) page.

- [Released](#released)
- [Coming next](#coming-next)
- [Not planned](#not-planned)

## Released

### v0.13.19: no wrong "You left" reminder

- A task that reminds on leaving no longer says "You left" for a place you never were at. The
  reminder comes only after you arrived there.

### v0.13.18: Isra and Mi'raj, and location accuracy

- **Isra and Mi'raj** has its own colours, icon and start screen, from 5 to 8 January 2027.
- **Location accuracy.** Location counts as allowed only when the phone's Location Accuracy is on
  too. If it is off, the reminder setup says so and opens the right settings page, and the map and
  Trip Mode no longer keep asking.

### v0.13.17: a shared trip, done together

- **Add tasks to a shared trip.** The person who shared it can add a task at any time, and can let
  the others add tasks too.
- **I'm on it.** Take a task, and everyone sees your name on it. Nobody else can take or complete it,
  and you can give it back.
- **Show me.** In Trip Mode, show the others where you are on the map. It is off until you turn it
  on, and only your latest place is kept.
- **Holiday logo.** The list of open apps shows the logo of the holiday at its full size.

### v0.13.16: a map with no connection

- **The map is no longer empty with no connection.** The app draws the roads and street names
  from the road data on the phone, in Trip Mode, on the Map tab and in the place picker. When the
  connection comes back, the usual map does too.
- **Every road within 250 km of you is kept on the phone**, not only within 50 km: about 50 MB, up
  to 100 MB.
- **Trip Mode shows the note of the task** in small text beside the distance. A long note
  scrolls in its place.

### v0.13.15: each phone is counted once

- **Clearing the app's data no longer counts the same phone again** (Android). The number the app
  sends for the install count stays the same on one phone, and nobody can read the phone's own ID
  from it. Phones counted already keep their first day.
- **Emulators are not counted.**

### v0.13.14: the map loads on slow mobile data

- **The map no longer stays empty on slow mobile data.** All maps share at most 6 connections to
  the map server, where Trip Mode could open over a hundred that blocked each other. What is in
  the middle of the screen loads first.
- **From Wi-Fi to mobile data** the map goes on loading over a new connection.
- **Report a bug** can say why the map did not load. The reason holds no place, and you can take
  it out before you send.

### v0.13.13: the holiday icon works, and updates are said while the phone sleeps

- **The icon, the look and the start screen of a holiday really change** (Android). A fault kept
  the icon of v0.13.11 and v0.13.12 from ever changing in the released app, and in v0.13.12 the
  look and the start screen with it.
- **The notification of a new version also comes while the phone sleeps** with the app closed, if
  the app's battery use is unrestricted. Android still picks the exact moment.

### v0.13.12: the start screen draws the logo

- **The logo is drawn when the app starts** (Android 12 and later): the lower line, the arc over
  the top, the four stops one by one, then the pin with a small bounce.
- **Every holiday has its own**, with its logo and colour. Before Android 12 it stands still.
- **Look, icon and start screen change at the same moment**, once you leave the app, or not at
  all.

### v0.13.11: the logo of the holiday everywhere

- **The icon on the home screen changes with the holiday** (Android), and so do the start screen
  and the logo on the welcome. They go back after the last day.
- **Always together**: a holiday whose icon is not inside the app does not show at all.
- **Faster**: a holiday turned on or off by us follows within seconds of the next opening, not
  after hours.

### v0.13.10: a newer version is always said

- **No silent app any more.** An old **Check for updates** switch, once off, stopped the pop-up,
  the notification and the line in Settings. The switch is gone, and what was saved is ignored.
- **A failed check is tried again** after a few seconds, whatever the reason was.

### v0.13.9: New Year, and a logo for each holiday

- **New Year 2027**: fireworks and a greeting at the top of My trips from 31 December to
  2 January.
- **A logo for each holiday** in the middle of the QR code when you share a trip on its days.
- **A missed reminder fixed**: a reminder could be lost when the app and the background reminder
  saved the same file at the same moment.

### v0.13.8: a newer version is said at once

- **A pop-up when there is an update** (Android), every time you open the app or come back to it,
  until you tap Update or Later. It never covers Trip Mode.
- **A notification too**, once for each version. With the app closed it now looks about every
  15 minutes, at any hour.
- **No silence on a busy mobile network**: when GitHub refuses to answer because too many phones
  share an address, the app reads the version another way.

### v0.13.7: a look for the holidays

- **Six holidays** (Ramadan, Eid al-Fitr, Eid al-Adha, Mawlid, Christmas and Easter) each have
  their own picture and greeting at the top of My trips, on their days only.
- **The days of your country.** The days can differ from one country to another. The phone finds
  its country itself; your location is not sent.
- **New days and looks without a new version**, so the app can follow the day that is announced.

### v0.13.6: reliable news about updates

- **Coming back to the app** now looks for a newer version too, not only opening it anew, and a
  check that failed is made again.
- **The update notification comes sooner** (Android): the app looks a few times a day while it
  is closed, and tries again later when a check could not be made.
- **Notifications turned off** no longer lose the news: it comes after you turn them on.

### v0.13.5: easier map and lists

- **A tap no longer moves the place** you are choosing. Drag the map to move it; a double tap
  zooms in around the pin.
- **Icons for frequent places.** Pick one of 22, in **Settings > Frequent places** or right under
  **Save as frequent place** when you add a task.
- **Swipe between Active, Upcoming and History** on My trips. The tabs stay at the top.
- **More room on the Map tab.** The panel of a chosen task is lower, and a tap beside the pins
  lets go of the task.

### v0.13.4: new road maps within a day

- **Road map updates** reach the phone within a day, and right after this update. Before, it
  could take up to 30 days, and places missing from the old map had no route.
- **When a map file is gone** from the server, the app gets the new list and tries again.

### v0.13.3: routes to places off the roads

- **Places far from any road** get a route: by road to the nearest one that leads there, then a
  dashed straight line, with the length of each part.
- **Longer trips** find the way round a settlement on small streets, and look further to the
  side when there is no route near the straight line.

### v0.13.2: notification sounds and update notifications

- **Notification sounds** (Android). Two sounds of its own, or the phone's, picked in
  **Settings > Reminders and voice**.
- **A notification for a new version** (Android), about once a day with the app closed and
  once for each version. The **Check for updates** switch turns it off.
- **Installing an update** shows a progress bar from the tap on Install.

### v0.13.1: join by QR code

- **QR code for sharing.** The share page shows the trip code as a QR code in the colours of
  the app, and **Scan code** on the Join page reads it with the camera. Typing and pasting the
  code still work. The camera is asked for only when you scan.
- **Round reminder circles.** The radius on the map is a true circle at every zoom, no longer
  made of short straight lines.

### v0.13.0: the new design

- **The reminder circle.** Every task shows the circle in which it reminds you, in the colour
  of its trip and, on the map, at its true size. Choosing a place shows the circle live while
  you change the radius.
- **Trips.** My trips shows the next task of each trip. A trip lists its tasks as stops along
  a line, with the next stop and its distance in a panel at the bottom.
- **Map and Trip Mode.** The next turn comes first, with one distance and one panel below the
  map.
- **Alerts** name the task first, then say whether you arrived at the place or left it.
- **Settings** is a short page, with pages inside for travel and maps, reminders and voice,
  theme and language, and about and help.
- **New look.** Square corners, flat surfaces and the IBM Plex Sans typeface in English and
  Arabic, light and dark, with a new logo and splash screen.

### v0.12.14: checked updates

- **Safer updates.** The app checks that a downloaded update is exactly the released file, not
  only that it has the right size. A wrong one is deleted and never installed.
- **Your road map stays.** When a newer map of your area can't be downloaded, the app keeps
  the one it has and tries again the next time.
- **Failed reminders are noted.** When a reminder could not be shown while the app was closed,
  the app keeps a short note of the error, without names of trips or places, and offers to
  send it the next time you open it. Nothing is sent unless you say so.
- **Safer sharing.** A join code can't be worked out from earlier ones. Codes look the same
  and still work for 10 minutes.

### v0.12.13: your data stays yours

- **No Android backup.** Android no longer copies the app's files to your Google account or
  to a new phone. To move to another phone, make a backup in the app's Settings and open
  that file there.
- **Old data is deleted.** A shared trip nobody opens for 180 days is deleted from the
  server, a phone not seen for 400 days leaves the install count, and bug reports are
  deleted 180 days after they were sent.
- **Safer releases.** A release can only be built with the real signing key, on a machine of
  its own. The main flow is also tested on an Android emulator.

### v0.12.12: limits on join codes and shared trips

- **Join codes can't be guessed over and over.** After 10 wrong codes in 10 minutes, or 50
  in a day, the server refuses every code from that person for a while, even a right one.
  Other people are not affected. The app says to wait at least 10 minutes and keeps the code
  you typed.
- **A limit on shared trips.** One person can share up to 50 trips at a time, with 10 MB of
  tasks in all, so the free server can't fill up. Past that, the app says to stop sharing a
  trip you no longer need. Trips on your phone are not limited.

### v0.12.11: map notice and error log

- **Map notice.** When map squares can't be downloaded, the map says so in English or
  Arabic instead of showing grey squares. The squares already on the phone stay, the map
  tries again every 20 seconds, and the notice goes away once squares load.
- **Errors after a crash.** The newest 10 errors the app could not handle are kept on the
  phone with personal details taken out. The next time it opens, the app asks once whether
  to send them; Review and send opens Report a bug so you see everything first.
- **Bug report files.** The server takes no new photos or videos once 800 MB are stored, so
  the free storage can't fill up, and Report a bug then offers to send the report without
  them.
- **Under the hood.** Flutter 3.50.4 and newer packages, and every build step fixed to an
  exact version.

### v0.12.10: settlements always avoided

- **No switch.** Routes and distances always keep away from the settlements and the
  500 m safety distance around them; the switch in Settings > Trips is gone. Phones that
  had turned it off avoid them again after the update. Routes outside the West Bank are
  the same as before, and the areas are still never drawn on the map.

### v0.12.9: places while you type

- **Search while typing.** In the place picker, saved places that match the words show at
  once, also offline. From three letters, places from Photon (komoot, on OpenStreetMap data)
  show once you stop typing for a moment; Search still runs the full OpenStreetMap search.
  Suggested addresses leave out regional councils and the Area A / B labels.

### v0.12.8: same-gender voice

- **One voice gender per sentence.** A name in the other language is said by the app's
  voice of that language with the same gender as the voice speaking: "Take the first
  exit… You arrived at أحمد" is female then female, or male then male. With no voice
  picked, the phone's default voices speak both languages as before.

### v0.12.7: fixes from a real trip

- **Each language in its own voice.** An Arabic task name in an English sentence is said by
  an Arabic voice, and an English name in an Arabic sentence by an English one.
- **Speech outside Trip Mode.** "Speak reminders in the car" is now **Speak reminders**, with
  **Only in the car** under it; turned off, arrivals are said on the phone's speaker too. The
  Map tab says the next turn of its route while you move, with a speaker button to mute it.
- **Complete and Pause at once.** They show straight away instead of after the save, and go
  back if the save fails. Complete uses a recent position instead of waiting for the GPS.
- **Re-centre and the arrow.** Trip Mode shows the arrow from the first position, by the GPS
  course or the compass. The Map tab starts at the last known position and follows you after
  the my-location button. Navigate no longer stutters while following.

### v0.12.6: no count switch

- **Settings no longer has Count this install.** The install count is for the team, so it
  is not a setting. It works as in v0.12.5 and sends the same few things. A phone that
  turned it off in v0.12.5 stays off. **Delete all my data** still removes the install from
  the server, and the privacy text says so in English and Arabic.

### v0.12.5: install count

- **How many phones have the app.** About once a day the app sends a random number made on
  the phone, the app version, the Android version and model, and where the app came from
  (this repository or Google Play). Nothing else: no location, trips, places or nickname,
  and no sign-in.
- **Settings > Count this install** turned it off (removed in v0.12.6); **Delete all my
  data** removes the install from the server. Development builds are never counted.
- **No Account row.** Settings no longer has the Account row; the app shows only what it
  does today. Sharing works as before, with no account.

### v0.12.4: report a bug

- **Report a bug** in Settings: write what went wrong, add up to 5 photos or videos, and
  send it to the GeoReminder team. A failed send keeps everything for another try.
- **Delete all my data** also deletes the bug reports you sent and their files.
- The privacy notice says what a report holds and who can read it.

### v0.12.3: ready for Google Play

- **A Google Play build from the same code.** One switch leaves out what Google Play does
  not allow: the built-in updater (Google Play updates the app itself), full-screen alerts
  over the lock screen (reminders show as normal notifications) and the prompt to skip
  battery optimisation. The APK here is not changed by it and still updates itself.
- **Android versions.** The app runs on Android 7.0 and later and is built for Android 16,
  the version Google Play asks for. Older phones, Android 12 for example, work as before.

### v0.12.2: fixes from driving with Trip Mode

- **Roundabouts** are one instruction with the exit to take: "At the roundabout, take the
  2nd exit onto Main Street", shown and spoken, in English and Arabic.
- **The Trip Mode map follows you again by itself** three seconds after a touch.
- **The map offline.** Parts of the map already seen stay on the screen offline, and Trip
  Mode keeps a little more around its edges.
- **Complete with a weak signal.** On a shared trip, Complete waits at most five seconds for
  the server, then the task is done on the phone and sent later.

### v0.12.1: settings, terms, your data and the first run

v0.12.0 was not released on its own; everything in it is here.

- **Welcome on the first run.** The app starts on its logo; the first run shows what the
  app does in four lines, with the terms and the privacy notice, then the reminder setup.
- **Delete all my data.** One button removes everything: your shared trips and your place
  on others' trips from the sharing server, and every trip, place, reminder, map square,
  setting and file on the phone. Offline, nothing is deleted and the app says so.
- **Terms and privacy.** The terms of use and the privacy notice, in English and Arabic.
- **About GeoReminder.** The version, the OpenStreetMap credit and the licences.
- **Every setting is kept** after closing the app.
- **Accessibility.** Every button has a TalkBack label, is large enough to tap and can be
  read against its background; layouts hold with the text size doubled, in English and
  Arabic.
- **"Trip finished"** shows at once after completing the last task.

### v0.11.6: routes anywhere in the world

- **Roads for the whole world, from free map squares.** The world's roads from
  OpenStreetMap are built into one-degree map squares once a month and hosted free on this
  repository. The app downloads only the squares around you and your trips, keeps them on
  the phone and routes offline from then on. **Settings > Trips > Maps around you** shows
  their size; **Download maps on mobile data** can limit downloads to Wi-Fi.
- **No more public road servers.** The app no longer asks the Overpass servers. The
  separate road maps of the West Bank and Gaza and of Jordan are replaced by the squares
  and deleted once the squares are in use.
- **Turn signs by car.** "No left turn", "no U-turn" and "only straight on" signs are
  followed by car; on foot they do not apply.
- **Proper roads and fewer turns.** Routes keep to main roads instead of winding through
  alleys, and prefer fewer turns; on foot, footways come first. The distance shown is
  always the real length.
- **Areas to avoid (engine only).** Routes can leave out areas to avoid and a safety
  distance around them, updated over the air with the map squares and never drawn on the
  map. No areas came with v0.11.6; the West Bank areas followed over the air in
  December 2026.

### v0.11.5: fixes from a drive home to Kobar

- **After a wrong turn the new route goes on ahead.** By car, a new route that starts by
  turning round counts as 1 km longer, so it keeps the way you are driving unless turning
  round saves more than that. Off the route, a new one is found every 10 seconds.
- **A turn is said once**, not again each time the route is worked out anew.
- **One Trip Mode voice for both languages.** Pick one voice; Trip Mode and the arrival
  reminders speak its language, from the next sentence, also mid-trip.
- **"You are 300 metres from Pharmacy."** Entering a stop's radius says how far it is.
  "You are at Pharmacy." waits until you are within 50 m.
- **A new task's radius suits the travel mode**: 300 m by car, 100 m on foot, until you
  pick one.

### v0.11.4: fixes from a drive in Ramallah

- **The map follows you and turns with you.** In Trip Mode and Navigate the map is zoomed
  in to street level, turned so the road you are on points up, and keeps you low on the
  map so more of the road ahead shows. Your dot becomes an arrow the way you go. Moving the
  map by hand shows a re-centre button.
- **Each turn is said twice, at the right time**: about 300 m before it by car (60 m on
  foot) and again at it, measured along the route. The next turn shows only after you have
  passed this one.
- **The route keeps following you** after a GPS error, instead of stopping until location
  was switched off and on.
- **A slow road server no longer shows "Offline"** on a working connection; it says the
  roads couldn't be downloaded, with a tap to try again.

### v0.11.3: Jordan's eastern desert

- **Jordan's offline road map reaches the eastern desert.** Routes from Amman to Safawi,
  Ruwaished or along the highway to Iraq come from the map on the phone, also offline,
  instead of ending in "Couldn't download the roads" with a straight line. Places across
  the borders (Al-Tanf, Al-Rutba, Turaif, Daraa) are still not taken for Jordan.
- **One broken road server dropped.** `overpass.private.coffee` answered every request with
  an error page, so asking it only used up the time a download has.

### v0.11.2: offline road maps, far routes and in-app navigation

- **No more waiting forever at "Downloading roads…".** Each request to a road server gives
  up after 25 seconds and a whole download after 60; the note then says the servers are
  busy and tapping it tries again.
- **Offline road map of the West Bank and Gaza** (about 10 MB), downloaded once. Routes and
  road distances there come from it at any distance (Jenin to Hebron), also offline.
- **Offline road map of Jordan** (about 7 MB), downloaded the first time a route is there.
  Amman to Aqaba works offline, and Ramallah to Amman comes from the two maps together.
- **Far places anywhere.** Places too far apart for the street download get a route from
  the streets near each place and the main roads between them, kept on the phone.
- **Settings > Trips > Offline road map:** one row per map, with its date and size. Both
  maps are checked for a newer one every 30 days.
- **Navigate stays in the app.** A navigation screen follows you along the road route, shows
  and speaks the next turn, and finds a new route when you leave it.
- **On foot shows on the map:** the route is drawn as dots and says "on foot".
- **Trip Mode stop card centred**, and trip details fit small phones with large text.

### v0.11.1: road routes and directions

v0.11.0 was not released on its own; everything in it is here, with the road download fixed
for busy servers.

- **Roads on the phone.** The roads around a trip are downloaded from OpenStreetMap
  (Overpass), kept on the phone and used again offline. Only the corners of the area are
  sent.
- **Shortest way by road.** The app's own Dijkstra and A* search, with no routing service.
  One-way streets count by car, not on foot.
- **Suggested order by road.** The note says whether the distances are by road, partly by
  road or straight-line, and why.
- **Route on the map and in Trip Mode** to a task, with its length ("2.2 km by
  road"). Without roads the line is straight and dashed, and the note offers to try again.
- **Turn-by-turn directions.** A list of steps, and Trip Mode speaks the next turn in
  English or Arabic. Leaving the route by more than 50 m finds a new one.
- **Settings > Travel:** By car or On foot.
- **Busy road servers.** A second operator's server is asked when the main one is full, the
  app waits and asks again when all are busy, and up to 2 by 2 squares of roads come in one
  request.

### v0.10.8: share imported trips, delete several trips, a sleeping server named

- **Imported trips can be shared.** An imported trip and its tasks get new ids, so the
  sharing server accepts them. Importing the same file twice gives two trips.
- **Delete several trips at once.** On My trips, press and hold a trip or tap Select trips,
  tick trips or Select all, then Delete selected.
- **"The sharing server is asleep"** instead of "You're offline" when the phone is online
  but the server isn't answering. The backend now reads from the server every 3 days to
  keep it awake.

### v0.10.7: updates you can follow, a battery step for any phone

- **App updates you can follow** (Android). The download shows its progress, goes on when
  you leave or close the app, and is picked up again instead of starting over.
  Notifications say when it is ready to install and when the update is done, and the app
  says when Android waits for you and while it installs.
- **Battery step for any phone.** Reminder setup's battery step names no phone brand.

### v0.10.6: Settings in cards and many trip files at once

- **Settings in cards.** Settings is grouped into Trips, Reminders and voice, Display and
  About. Clearer names: Reminder setup, Theme, and Auto instead of System. The chosen theme
  and language are filled and ticked, and with very large text the choices stack.
- **Import many trip files.** Import a trip picks several files at once, or (Android) a
  folder with the folders under it. Bad files are named and left out; the rest import.

### v0.10.5: one release key and updates from the app

- **Updates keep your data.** Every release is now signed with one GeoReminder release key,
  so a new version installs over the old one. Moving from v0.10.4 or older needs one
  uninstall; see [The release key](install.md#the-release-key).
- **Updates from inside the app** (Android). The app checks for a newer version when it
  opens, and **Settings > App updates** downloads it and hands it to Android to install.

### v0.10.4: a male and a female voice

- **Voices.** Settings > Trip Mode voice offers English 1 (male), English 2 (female),
  Arabic 1 (male) and Arabic 2 (female) with Google's voices. Other speech engines keep
  two numbered voices.

### v0.10.3: calendar room, arrivals said in the car, two voices

- **Calendar.** The day's trips fill the space under the month; the day and New trip stay
  at the top while the list scrolls.
- **Arrivals said in the car.** With the new Settings switch on, an arrival reminder is said
  out loud while the phone plays through car or Bluetooth audio (Android).
- **Voices.** Two voices per language, in a fixed order.

### v0.10.2: start early, complete away, and ready reminders

- **Start early.** A trip planned for a later day is started on purpose: "Start this trip
  early?" before completing, finishing or opening Trip Mode.
- **Completing away from the place** asks first; trips that are only yours get a 5-second
  Undo.
- **Choosing a place** starts where you are; **Locate me** moves the pin to you.
- **Trip details** say whether the trip's reminders can come, and tapping fixes it.

### v0.10.1: quality review fixes

- **Clearer lists.** Active, Upcoming and History stay whole on a narrow phone; each list
  has its own empty message; New trip from Upcoming starts tomorrow.
- **Calendar.** "+N" on days with more than three trips.
- **Tasks and forms.** A task card shows its place; the task form names its trip; closing a
  changed form asks "Discard changes?".
- **Join a trip.** Paste code, and Arabic digits are accepted.
- **Voice sample and trip details.** The sample playing is marked and can be stopped; trip
  details say the trip's state and schedule.

### v0.10.0: History and trip files

- **History search and filters.** Search finished trips by trip, task or place, filter by
  All done, Not all done or Shared, newest first.
- **History details.** When each task was done, and on a shared trip who did it.
- **Export and import.** Save a trip as a file and import it on another phone. A trip that
  is already there is added as a copy. Nothing is uploaded.

### v0.9.0: calendar and repeating trips

- **Repeating trips.** A time of day, and repeat daily, weekly on chosen days or monthly,
  every 1 to 99, until a date. Finishing one keeps a copy in History and plans it again.
- **Calendar tab.** A month with each trip's colour on its days, and the picked day's trips.
- **Trip-day reminders.** A notification on the trip's day, at its time or 8:00, even with
  the app closed.

### v0.8.6: an Arabic voice for Trip Mode

- **Arabic speech.** With the app in Arabic, Trip Mode says every prompt in Arabic, with
  Arabic count forms for distances and Western digits.
- **Settings > Trip Mode voice.** Numbered English and Arabic voices, each with a ▶
  sample; the picks are kept.

### v0.8.5: Arabic

- **Settings > Language.** System (the default, follows the phone), English or العربية;
  the app switches at once.
- **Every screen in Arabic,** laid out right to left, with Western digits and Arabic counts.
- **Reminders and messages** in the chosen language, also when the app is closed.

### v0.8.4: every trip on one map

- **All active trips at once.** The Map tab shows every active trip's tasks, each trip in
  its own colour; the pin's icon shows open, next, locked or done.
- **Filter.** With more than one active trip, a row of chips picks All or one trip.
- **Trip colours on Home.** Active and Upcoming cards have a dot in the trip's colour.

### v0.8.3: your position on the map

- **Blue dot.** The Map tab shows where you are, with a circle as wide as the GPS accuracy,
  and a button that moves the map to you.
- **Direction.** A cone on the dot points the way the phone faces; while moving fast it
  follows the direction of travel.
- **Battery.** Location and the compass run only while the Map tab is on screen.

### v0.8.2: first-launch setup, light and dark

- **Permissions on the first launch.** The first time the app opens, it walks through the
  reminder setup: location all the time, notifications, the car connection (Android) and the
  battery setting. Every step can be skipped, and it is offered once.
- **Light and dark mode.** Settings > Appearance picks System (the default), Light or Dark.
- **Complete is a button.** In a task's sheet, Complete is now a full-width button; a locked
  task shows a grey "Complete (locked)" button.

### v0.8.1: who completed what

- **Done by.** On a shared trip, each done task shows who completed it ("Done by Adam", or
  "Done by you"). The names stay on the phone after sharing stops.
- **Trip Mode tells the driver.** When someone else completes a task while Trip Mode is
  open, it says so ("Adam completed Bank.") and shows the line on screen.

### v0.8.0: doing a shared trip together

- **Completions everyone sees.** Completing a task on a shared trip shows it as done on every
  phone within a few seconds while the app is open there, with no refresh.
- **Catching up.** A phone that was closed or offline gets what it missed when the app opens,
  comes back to the front, reconnects, or when the trip is opened.
- **Completing offline.** A task completed with no connection is done on your phone at once
  and sent later. Tasks that others wait for are sent first.
- **Same rules for everyone.** A locked task stays locked on every phone, checked on the
  server too. If two people complete the same task, the first completion is kept.
- **Live participants.** Someone who joins appears on the code screen by themselves.
- A phone on a trip whose sharing was stopped turns it into a normal trip at its next sync,
  keeping its completions.

### v0.7.0: sharing a trip

- **Nickname** instead of an account: the app signs in anonymously the first time you share
  or join.
- **Share a trip**: a 6-character code valid for 10 minutes, **Copy**, **New code**, and
  the list of participants. At most 10 people per trip.
- **Join a trip** from My trips by typing the code. The trip is saved as a read-only copy.
- **Stop sharing**: everyone else loses access and the trip becomes a normal trip again.
- A clear message for a wrong or expired code, a full trip, being offline and a sleeping
  server.
- Limit: a joined trip is a copy. Completions don't show on the other phones yet (v0.8).

### v0.6.3: Trip Mode location fix

- Trip Mode shows "Location unavailable" as soon as the phone's location is turned off, and
  the distance comes back by itself when it is turned on again.

### v0.6.2: reminder fixes

- Trips planned for a later day now remind on their day, even if the app is not opened.
- A reminder left over from a finished trip can no longer change it. **Complete** on it does
  nothing, an open alert closes itself, and no task of a finished trip can be completed.

### v0.6.1: pause, resume, offline place picker

- **Pause trip** and **Resume trip** in a trip's menu. A paused trip shows a **Paused** chip.
- A paused trip gives no task reminders. Reaching one of its places shows one reminder
  instead: **"Don't forget your trip"**, with **Resume**.
- The place picker says when you are offline, and still lets you place the pin and save.
- Two frequent places can't have the same name.

### v0.6.0: Trip Mode

- Trips are now planned, active, paused or finished.
- **Trip Mode**: one large screen with the next stop and its distance, **Complete**, and
  spoken prompts through the phone's own voice.
- The app offers Trip Mode when the phone connects to the car by Bluetooth (optional
  **Connect to your car** step in the reminder setup).
- Fixes: the release APK no longer crashes at launch; screen reader labels in the reminder
  checklist; task count on small screens.

### v0.5.0: reminders

- **Arrive and leave reminders**, even when the app is closed, with **Complete** and
  **Later** on the notification and a full-screen alert.
- Arriving at a locked task says what to complete first.
- A guided **Reminders** setup in Settings: location all the time, notifications, battery
  and sleeping apps.
- Up to 100 places watched on Android (20 on iPhone), picked by priority. They are watched
  again after a reboot or an update.

### v0.4.0: map and places

- Places are picked on an **OpenStreetMap** map with a radius circle, or found by **address
  search**.
- **Frequent places**, saved in Settings and offered as chips in the place picker.
- The **Map** tab shows the active trip's tasks as pins (done, next up, locked, open), with
  **Complete** and **Navigate**.

### v0.3.1: first release

- Trips and tasks, on the phone only.
- Tasks that **wait for other tasks**, with locked tasks and no loops allowed.
- **Suggested order** by straight-line distance that respects what waits for what.
- Home tabs: Active, Upcoming and History. Light and dark theme. The app icon.
- Before it, two versions without screens built the sharing backend (v0.1.0) and the app's
  data and storage layer (v0.2.0).

## Coming next

Plans can change. Each item lists the version it is planned for.

| Version | What |
|---|---|
| **v0.13.x** | **Checking and fixing.** Fixes found while testing v0.13.0 on real phones. The areas to avoid in the West Bank (the settlements, with a 500 m safety distance) are sent over the air since December 2026, without an app update. |
| **v1.0** | **First full release.** The last 0.13 version, released again as 1.0 once it has been tested and confirmed ready for everyday use. |
| **v1.1** | **iPhone.** The iPhone version already builds and is being tested on a real iPhone. |

The release key arrived in v0.10.5: from then on every version installs over the last one.
Moving from v0.10.4 or older needs one uninstall; see
[The release key](install.md#the-release-key).

## Not planned

- **Times, arrival estimates or trip durations.** GeoReminder shows distances only, by
  design.
- **A full navigation app.** GeoReminder shows the road route, its steps and the next turn,
  but no lanes, traffic or speed. **Navigate** still hands the place to your maps app.
- **Uploading your location**, including for shared trips.
- **Ads or tracking.**
