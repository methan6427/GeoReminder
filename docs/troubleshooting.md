# Troubleshooting

[Back to the README](../README.md)

- [I get no reminders at all](#i-get-no-reminders-at-all)
- [Reminders come late](#reminders-come-late)
- [Reminders stop after a while](#reminders-stop-after-a-while)
- [The alert does not open over the lock screen](#the-alert-does-not-open-over-the-lock-screen)
- [Some tasks never remind](#some-tasks-never-remind)
- [A trip planned for today does not remind](#a-trip-planned-for-today-does-not-remind)
- [No reminder on a trip's day](#no-reminder-on-a-trips-day)
- [I can't complete a task](#i-cant-complete-a-task)
- [My car is not noticed](#my-car-is-not-noticed)
- [No blue dot on the map](#no-blue-dot-on-the-map)
- [Trip Mode doesn't speak Arabic](#trip-mode-doesnt-speak-arabic)
- [Trip Mode says "Location unavailable"](#trip-mode-says-location-unavailable)
- [The map is blank or grey](#the-map-is-blank-or-grey)
- [Address search finds nothing](#address-search-finds-nothing)
- [The route is a straight dashed line](#the-route-is-a-straight-dashed-line)
- [The first route takes a while](#the-first-route-takes-a-while)
- [The route or a turn looks wrong](#the-route-or-a-turn-looks-wrong)
- [A trip file won't import](#a-trip-file-wont-import)
- [Android won't install the APK](#android-wont-install-the-apk)
- [An update from the app doesn't install](#an-update-from-the-app-doesnt-install)
- [Reporting a problem](#reporting-a-problem)

## I get no reminders at all

Open **Settings > Reminders and voice > Reminder setup** and check every line of the checklist. Reminders need all of
these:

1. **Location: Allow all the time.** "Only while using the app" is not enough. In the
   phone's settings: **Apps > GeoReminder > Permissions > Location > Allow all the time**.
2. **Notifications allowed** for GeoReminder.
3. **Location turned on** for the phone (the quick settings tile).
4. **Google Play services** installed and up to date. The phone's geofencing comes from it.
   Phones without the Play Store (for example many Huawei phones) can't give reminders.
5. The trip must be **active** (or planned for today), not paused or finished, and the task
   not done yet.

After changing any of these, open the app once. It sets the reminder places up again.

## Reminders come late

Android may hold a reminder back for **2 to 3 minutes** after you arrive. This is normal.
The phone checks your position less often to save battery. A few things make it slower:

- **Battery saver** on. Turn it off for the trip, or set GeoReminder's battery use to
  **Unrestricted**: **Apps > GeoReminder > Battery > Unrestricted**.
- A very small **radius**. Phone location can be 20 to 50 m off, more inside buildings. A
  radius of 100 m or more is reliable; 50 m may only fire once you are well inside.
- Walking past quickly. If you leave before the phone notices, there may be no reminder.
- **Wi-Fi turned off.** Phones use nearby Wi-Fi to find their position cheaply. Leaving
  Wi-Fi on (it does not need to be connected) gives quicker reminders.

## Reminders stop after a while

Some phones put apps to sleep after a few days without use, and then drop their reminders.

- All Android phones: **Apps > GeoReminder > Battery > Unrestricted**.
- If your phone's battery settings have a list of sleeping apps (often under **Background
  usage limits**), make sure GeoReminder is not on it, and add it to the apps that never
  sleep if there is such a list.
- If your phone has an **Autostart** setting, allow it for GeoReminder, and set its battery
  use to **No restrictions**. <https://dontkillmyapp.com> has steps for many phones.

The reminder setup's checklist has an **Open phone settings** button that goes to the right
place on most phones.

## The alert does not open over the lock screen

On Android 14 and later, the phone may not let apps open a full-screen alert by
themselves. The reminder then shows as a normal notification at the top of the screen.
Tapping it opens the alert. Nothing is lost.

To allow it: **Settings > Apps > Special app access > Full screen notifications** (the name
differs by phone), then turn it on for GeoReminder.

## Some tasks never remind

- **Too many tasks.** Android watches at most **100 places** per app (iPhone: 20). With
  more tasks than that across all your trips, the app picks: tasks you can do now first,
  nearest first, then locked tasks, then paused trips, then trips planned for a later day.
  The rest wait until a place is freed. Finishing or deleting old trips frees places.
- **Arrive, Leave or Both.** A task set to **Leave** says nothing on arrival. Check
  **Remind me when I** in the task.
- **Already there.** If you were already inside the place when the trip started or its day
  began, the phone reminds the next time you arrive, not right away.
- **"You left" for a place you never were at.** Versions before v0.13.19 could say this, for
  example just after the task was added: update the app.
- **One reminder per visit.** Staying at the place does not repeat the reminder. Leave and
  come back to get it again.

## A trip planned for today does not remind

A trip planned for a day reminds from the start of that day. Check the trip's date: a trip
dated tomorrow shows under **Upcoming** and says nothing yet. A **paused** trip gives only one
"Don't forget your trip" reminder per arrival, not its task reminders. Resume it from its
**More options** menu.

## No reminder on a trip's day

- The trip-day reminder comes at the trip's time, or at 8:00 when it has none. A time that
  had already passed when you saved the trip gives no reminder that day.
- Check that the **Trip days** channel is on: phone **Settings > Apps > GeoReminder >
  Notifications**.
- Android may hold it back a few minutes while the phone is idle. Battery saver makes this
  longer; see [Reminders come late](#reminders-come-late).
- Finished trips and trips with no date never remind.
- After changing time zone, open the app once so the reminders follow it.

## I can't complete a task

- **Complete (locked):** the task waits for another task. Complete that one first. The
  task's card says which one: "Complete *task* first".
- **Finished trip:** a trip in **History** can't change. **Complete** on an old reminder of a
  finished trip does nothing, by design.
- **Planned for a later day:** the trip must be started first. **Start early** (on the trip,
  or in its menu) asks "Start this trip early?"; **Start now** moves it to Active.
- **"Complete *task* here?"** means the phone seems to be away from the place, or doesn't
  know where it is. **Complete anyway** completes it. Indoors a poor position fix can ask
  even when you are there.
- **Undo** only lasts 5 seconds and only on a trip that is only yours. After that, or on a
  shared trip, a done task stays done.

## My car is not noticed

Trip Mode offers itself when the phone connects to the car by Bluetooth. If it does not:

1. **The permission.** The car step in **Settings > Reminders and voice > Reminder setup** must have **Nearby devices**
   allowed (Android 12 and later). Check **Apps > GeoReminder > Permissions > Nearby
   devices**.
2. **The app must be running**, open or in the background. A closed app (swiped away, or
   not opened since the phone started) does not notice the car.
3. **The kind of device.** The app recognises a car by the kind of Bluetooth device it
   reports: car audio or hands-free. Some car kits, adapters and FM transmitters report
   themselves as headphones or speakers, and then they are not noticed. Open Trip Mode by
   hand with the car button on the trip's screen.
4. **A trip to offer.** It offers the trip under way (active or paused), or else a trip
   planned for today, and only one that has a task left to do.
5. **Already answered.** Each trip is offered once while the app is open. If you tapped
   **Not now**, it is not asked again until the app is restarted.
6. Trip Mode already open: nothing is offered.

## No blue dot on the map

- The button at the bottom right shows a crossed-out icon when location is off or not
  allowed. Turn on location for the phone and allow it for GeoReminder
  (Settings > Reminders and voice > Reminder setup).
- From v0.13.18 the phone's **Location Accuracy** must be on too. With it off, location counts as
  not allowed. Turn it on in the phone's location settings (it may be inside **Location
  services**); **Settings > Reminders and voice > Reminder setup** opens the right page.
- Indoors the first position can take a while; the button says it is still looking.
- If the cone points the wrong way, move the phone in a figure eight away from metal and
  magnets to calibrate the compass.

## Trip Mode doesn't speak Arabic

- Trip Mode speaks the app's language. Check **Settings > Theme and language**.
- The phone needs an Arabic voice. Google's engine may need it downloaded first: phone
  **Settings > Text-to-speech** (the place differs by phone), then Google's settings >
  Install voice data > Arabic. **Settings > Reminders and voice > Trip Mode voice** says when none is installed.
- A picked voice that was removed from the phone falls back to the default.
- Only one Arabic voice, or no "(male)" or "(female)" next to it: the phone has only one
  gender of Google's Arabic voices, or uses another speech engine. Google's engine lists
  both after the Arabic voice data is installed.

## Trip Mode says "Location unavailable"

Trip Mode still works without your position; it just can't show the distance.

- Allow location for GeoReminder and turn on location for the phone.
- From v0.13.18 the phone's **Location Accuracy** must be on as well. Turn it on in the phone's
  location settings, and Trip Mode goes on by itself. Before that version Google's question about
  it could keep coming back.
- "Finding your location" for a long time usually means you are indoors. It updates once the
  phone gets a fix.

## The map is blank or grey

The map pictures come from OpenStreetMap over the internet. Without a connection the app
shows "You're offline" and draws the roads and street names from the road data on the phone
(v0.13.16 and newer). Everything else works offline: you can still move the pin and save a place
in the place picker, and reminders still come.

If the map is still empty offline, the roads are not on the phone yet. Open the app on Wi-Fi for
a few minutes; **Settings > Travel and maps** shows their size. Further than 250 km from where you
last had a connection the map can stay empty.

On slow mobile data the map fills from the middle of the screen outwards and can take a while.
Versions before v0.13.14 could leave it empty there: update the app. If it stays empty, use
**Settings > About and help > Report a bug**: the app adds why the map did not load, and you
can read that and take it out before you send.

## Address search finds nothing

- Places suggested while you type need three letters and a short pause. The full search
  runs when you press search on the keyboard; it can find places the suggestions miss.
- Try a shorter text: a street or place name and the town ("Birzeit University", "Main St,
  Ramallah").
- Results near the pin come first. Move the pin closer to the area, then search again.
- Search needs the internet. Without it, drag the map to the place instead.

## The route is a straight dashed line

The app had no roads to use, and the note under the line says why. The distance shown is
then the straight line.

- **"Offline, and no roads saved here"**: connect to the internet and tap the note to try
  again. Once the roads are downloaded they work offline.
- **"Couldn't download the roads"**: the map squares could not be downloaded. Check the
  connection, and **Settings > Travel and maps > Download on mobile data** if you are not on
  Wi-Fi, then tap the note to try again. Squares already downloaded are kept.
- **"Too far apart for road data"**: the places are so far apart that even the main roads
  between them are too much to download.
- **"This trip's map isn't on the phone"**: the task is far away. Tap the note to see the
  size of its map and download it.
- **"No road data here"** or **"No road route found"**: the map has no road within 50 km of
  the place, or its roads do not join up (for example across the sea). Before v0.13.3 this also
  came for any place more than 250 m from a road: update the app. Before v0.13.4 a phone could
  keep an old road map for up to 30 days, which also gave this message: update the app. Lebanon
  and most of Syria were added to the road map on 26 December 2026; the app gets the new map by
  itself, with no app update. On very long trips the app uses main roads only, so a few are not
  found even though the roads exist, for example Kobar to Cairo. Moving the task's pin next to a
  road can help. On foot, footpaths count too (**Settings > Travel and maps**).

The suggested order says the same in its note ("Distances are straight-line: …").

## The first route takes a while

The first route in a new area downloads its map squares; the note says "Downloading roads and finding the route…" meanwhile. Later routes in the same area use the squares
saved on the phone and need no download. The squares around you download by themselves in
the background, so most routes near you need none.

## The route or a turn looks wrong

- Routes follow the roads on OpenStreetMap, which may be missing a road or have an old
  one-way or turn sign. Anyone can correct OpenStreetMap at <https://www.openstreetmap.org>;
  the map squares are built again each month, and the app checks for newer ones every 30
  days.
- By car, one-way streets and turn signs are followed, and main roads are preferred; check
  **Settings > Travel and maps** if you are walking.
- A short "Turn left" or "Turn right" without a street name is often a path or a lane with
  no name on the map.

## Sharing says I'm offline

Sharing, joining and stopping sharing need an internet connection; nothing changes on the
phone or the server until they work. Check mobile data or Wi-Fi and tap **Try again**. The
rest of the app works offline.

## Sharing is starting

Your phone is online, but the sharing server is not answering yet. It is on a free plan that
can go to sleep when nobody uses it, and a scheduled job reads from it every day to keep it
awake. Wait a minute and tap **Try again**. Your trips are safe on this phone. If it lasts
more than a day, [open an issue](https://github.com/methan6427/GeoReminder/issues/new/choose).
Before v0.13.0 the app said "The sharing server is asleep" or "The server is waking up".

## The join code doesn't work

- "That code is wrong or has expired.": a code works for **10 minutes**. Ask the owner to tap
  **New code** and send it again.
- Check the six letters and digits.
- "This trip is full.": a shared trip holds at most 10 people.
- "Too many wrong codes.": after 10 wrong codes in 10 minutes, or 50 in a day, no code works
  for a while, even a right one. Wait at least 10 minutes, then try again. After 50 in a day
  the wait can be up to a day. Codes last 10 minutes, so you may need a new one.
- The camera does not read the QR code: hold the phone so the whole code is inside the corners,
  turn up the brightness of the other phone, or type the six characters under **Trip code**.
- Scanning with the phone's own camera app opens a web page with the code. Copy it there, then
  tap **Join** and **Paste code** in GeoReminder.

## I can't share another trip

"You're sharing too much already.": one person can share up to 50 trips at a time, with 10 MB
of tasks in all. Open a shared trip you no longer need, tap the share button and choose
**Stop sharing**, then try again. The trip stays on your phone.

## A task I completed doesn't show on the other phone

A completion normally shows on the other phones within a few seconds.

- **The other phone must have the app open** to see it live. A phone where the app was
  closed catches up when the app opens, or when you open the trip.
- **Both phones need internet.** A task completed offline shows as done on that phone at
  once and is sent when the connection is back (or when the app is opened again). There is
  no "waiting to send" sign yet.
- On the code screen, a new participant appears by themselves. If one is missing after a
  connection drop, tap **Refresh participants**.
- A done task with no **Done by** name: the phone has not loaded that person's nickname yet.
  Opening the trip with internet loads it.
- Still missing after opening the trip on both phones with internet? [Open an issue](https://github.com/methan6427/GeoReminder/issues/new/choose).

## A shared trip says "Sharing has stopped"

The owner stopped sharing it. The trip stays on your phone as a normal trip of your own, with
what was done, and you can edit it. Ask the owner for a new code to share again.

## I can't edit a shared trip

The tasks of a shared trip can't be changed or deleted, so everyone's copy stays the same. The
owner can **Stop sharing** on the code screen to edit it again. New tasks can be added from
v0.13.17: by the owner, and by the others when **Members can add tasks** is on.

## A trip file won't import

- **"Couldn't import this file"**: the file is not a GeoReminder trip file, or it was
  changed or cut short on the way. Ask for the file again, sent as a file, not pasted as
  text. Android shows every file in the picker because it does not know `.georeminder`.
- **It asks to update the app**: the file comes from a newer version. Install the
  [latest release](https://github.com/methan6427/GeoReminder/releases/latest) and import again.
- **Import is greyed out**: no trip is ticked. A trip already on the phone starts unticked;
  ticking it adds a copy.
- **An imported trip is not shared**: that is on purpose. Share it again from this phone,
  or join the original with its code.
- **An imported trip can't be shared**: it was imported with a version older than v0.10.8,
  which kept the file's ids. Delete it and import the file again.

## Android won't install the APK

- **"Install blocked" / "For your security…":** allow installs for the browser or file
  manager you opened it from. See [Install](install.md#android).
- **Play Protect warning:** choose **Install anyway**. The app is not on the Play Store yet.
- **"App not installed" when updating:** you are installing an older version over a newer
  one, or the file did not download fully. Download the latest release again.
- **"There was a problem parsing the package":** your Android is older than 7.0.
- **"App not installed" or "conflicts with an existing package" going to v0.10.5:** the
  installed copy (v0.10.4 or older) was signed with a different key. Save your trips as
  files, uninstall, install, then import them. See
  [The release key](install.md#the-release-key). Needed once only.

## An update from the app doesn't install

These are the messages in **Settings > App updates** (Android, v0.10.5 and newer).

- **"To install updates, allow GeoReminder to install apps…":** tap the button, turn on
  **Allow from this source**, come back and tap **Download and install** again.
- **"The update was not installed.":** you left Android's screen with **Cancel**, or chose
  **Don't install** when Google Play Protect asked to scan the app. Tap **Download and
  install** again and let Play Protect scan; it may ask for each update while the app is
  not on the Play Store.
- **"This copy of the app was signed differently…":** your copy is v0.10.4 or older. See
  [The release key](install.md#the-release-key).
- **"There is not enough space on the phone for the update.":** the APK is about 60 MB,
  and Android wants several times that free while it installs, on top of the space it
  keeps in reserve. Free some space (for example delete videos or unused apps) and try
  again.
- **"Could not reach the update server…":** no connection, or GitHub took too long. Before
  v0.13.8, GitHub also allowed only 60 checks an hour from one network address; try again later.
- **"Waiting for a connection":** the phone lost its connection. The download goes on by
  itself when the connection is back; nothing to do.
- **"The download did not finish.":** Android gave up on the download, for example after a
  long time with no connection. Tap **Download and install** again.
- **"Downloaded. Tap Install to install it.":** the download finished while the app was
  away. Tap **Install**, or tap the **GeoReminder … downloaded** notification.
- **The app closed and nothing changed:** Android closes the app while it installs the
  update. Tap the **GeoReminder updated** notification, or open the app again;
  **Settings > App updates** shows the installed version.

If nothing helps, download the APK from
[Releases](https://github.com/methan6427/GeoReminder/releases/latest) and install it by hand.

## Reporting a problem

[Open an issue](https://github.com/methan6427/GeoReminder/issues/new/choose) and include:

- phone model and Android version
- app version (the release you downloaded, for example v0.10.5)
- what you did, what you expected and what happened
- for reminders: the task's radius, **Arrive/Leave/Both**, and whether battery was set to
  Unrestricted

Please don't post your trips' real addresses in a public issue.
