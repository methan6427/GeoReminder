# User guide

[Back to the README](../README.md) · This guide describes version 0.13.19.

1. [The idea in one minute](#the-idea-in-one-minute)
2. [The first run](#the-first-run)
3. [The main screens](#the-main-screens)
4. [Trips](#trips)
5. [Tasks](#tasks)
6. [Tasks that wait for other tasks](#tasks-that-wait-for-other-tasks)
7. [Suggested order](#suggested-order)
8. [Picking a place](#picking-a-place)
9. [Frequent places](#frequent-places)
10. [The Map tab](#the-map-tab)
11. [Road routes and directions](#road-routes-and-directions)
12. [Setting up reminders](#setting-up-reminders)
13. [Reminders](#reminders)
14. [Pausing a trip](#pausing-a-trip)
15. [Trip Mode](#trip-mode)
16. [Connecting to your car](#connecting-to-your-car)
17. [Sharing a trip](#sharing-a-trip)
18. [Finishing a trip and History](#finishing-a-trip-and-history)
19. [Moving a trip with a file](#moving-a-trip-with-a-file)
20. [About, terms and your data](#about-terms-and-your-data)
21. [What is not in the app yet](#what-is-not-in-the-app-yet)

---

## The idea in one minute

You plan a **trip**: a group of **tasks** you want to do on one outing. Each task has a
**place**. When you reach that place, your phone reminds you, even if GeoReminder is closed.

Some tasks must happen in order: you can't hand in a form before you've printed it. You can
say a task **depends on** another one; it then stays **locked** until the other is done.

GeoReminder can **suggest an order** for the tasks that are left, and **Trip Mode** gives you a
large, simple screen for the road.

Example: *Saturday errands*

| Task | Place | Depends on |
|---|---|---|
| Print the form | Copy shop | |
| Get the ID copy | Municipality | |
| Hand in the form | University registry | Print the form, Get the ID copy |
| Buy medicine | Pharmacy | |

"Hand in the form" stays locked until both tasks it waits for are done. If you pass by the
registry early, the reminder says what to finish first.

## The first run

The app starts on the GeoReminder logo. The first time, a welcome page follows, **Reminders
that go off where you need them**, with what the app does in four lines:

- Plan a trip: places, and what to do at each.
- Draw a circle around each place. Step inside and your phone reminds you.
- Follow the road to the next task, also offline.
- Trips stay on your phone unless you share one.

It links the terms of use and the privacy notice; using the app means agreeing to the
terms. **Get started** goes on to the [reminder setup](#setting-up-reminders), or straight
to **My trips** on a phone that already allows everything. The welcome is shown once;
leaving it with **Back** counts as seen.

The whole app works with TalkBack, with the phone's text size made larger (up to double)
and in Arabic, right to left.

## The main screens

The bar at the bottom has four tabs:

| Tab | What it shows |
|---|---|
| **Trips** | Your trips, in three tabs: Active, Upcoming and History. **Join** at the top joins a shared trip. |
| **Map** | Every active trip's tasks as pins on a map, each trip in its own colour. |
| **Calendar** | A month with your trips on their days, repeats included. |
| **Settings** | A short list: Frequent places, Import a trip, **Travel and maps** (by car or on foot, map downloads), **Reminders and voice** (Reminder setup, the notification sound, Speak reminders, Trip Mode voice, the car), **Theme and language**, App updates, **About and help** (About GeoReminder, Terms of use, Privacy, Report a bug) and Delete all my data. The ones in bold open a page of their own. Every choice is kept after closing the app. |

**App updates** (Android). Every time you open the app or come back to it, it asks whether a
newer version exists. If so, a pop-up says so and stays until you tap **Update** or **Later**
(before v0.13.8, a short message at the bottom of the screen). **Settings > App
updates** shows the installed version, checks again, shows what is new, and downloads and
installs the update with **Download and install**; Android asks you to confirm. The download
shows its progress and goes on if you leave or close the app, and notifications say when it
is ready to install and when the update is done. Your trips and settings are kept. A
notification also says when a new version is out, once for each version, and from v0.13.13 also
while the phone sleeps, if the app's battery use is unrestricted. Full
steps: [Install > Updating](install.md#updating).

**Light or dark.** The app follows your phone's light or dark theme. To keep it in one look,
open **Settings > Theme and language** and pick **Light** or **Dark**; **Same as phone** goes
back to the phone's setting. The choice is kept after closing the app.

**Arabic or English.** The app follows your phone's language: Arabic on an Arabic phone,
otherwise English. To choose yourself, open **Settings > Theme and language** and pick
**English** or **العربية**; **Same as phone** goes back to the phone's language. The app switches at once and keeps
the choice. In Arabic every screen, reminder and message is in Arabic and the app is laid
out right to left. Numbers, distances and dates keep Western digits ("150 م", "1.2 كم").
Names you type (trips, tasks, places) are shown as you typed them.

## Trips

### Create a trip

1. On **My trips**, tap **New trip**.
2. Enter a **Title** (up to 40 characters), for example "Saturday errands".
3. The **date** is today unless you change it. Tap **Date and repeat** to change the date,
   add a time, or make the trip repeat (see [Repeating trips](#repeating-trips)).
4. Add **Notes** if you like, then tap **Save**.

Closing the trip form or the task form with something changed (✕, the back button or the
back gesture) asks **Discard changes?** with **Keep editing** and **Discard**. With nothing
changed it closes at once.

### Repeating trips

**Date and repeat** on the trip form opens a sheet with:

- **Date**, and an optional **Time**. A trip with a time reminds you at that time on its day
  (see [Trip-day reminders](#trip-day-reminders)).
- **Does not repeat**, **Daily**, **Weekly** or **Monthly**. The **−** and **+** buttons set how
  often: every 2 days, every 3 weeks, every 6 months, up to 99.
- **Weekly** repeats on the days you tick, for example Mon and Sat. At least one day must be
  ticked.
- **Monthly** repeats on the same day of the month. In a shorter month it falls on the last
  day: a trip on the 31st is on the 30th in November.
- **Ends**: **Never**, or **On** a date. An end before the next repeat is refused.

**Done** stays off and the sheet says why while something is not right. The form then shows
the schedule on one line, for example "Sat, 7 Nov · 9:30 AM · Every week on Sat".

**Finishing a repeating trip** keeps a finished copy in History and plans the trip again for
its next day, with its tasks not done: "Trip finished. Planned again for Sat, 14 Nov". After
the end date it finishes like any other trip. A shared trip that repeats is not planned
again; it finishes like any other trip.

### Where trips are listed

| Tab | Trips in it |
|---|---|
| **Active** | Trips dated today or earlier that are not finished, and any trip you have started, whatever its date. A paused trip shows a **Paused** chip. |
| **Upcoming** | Trips planned for a later day. |
| **History** | Finished trips, newest first, with the day each was finished. Search and filters are at the top (see [History](#finishing-a-trip-and-history)). |

Each trip card shows the next task with its place and radius, and how many tasks are done, for
example "2 of 5". Active and Upcoming cards have a circle in the trip's colour, the same
colour as its pins on the map. A
new trip gets the colour the fewest active trips use; with more than eight, colours repeat.

Tap a tab or swipe to the side to change the list. The tabs stay at the top while a list
scrolls.

An empty list says so: "No active trips", "No upcoming trips". **New trip** on Upcoming
starts the trip tomorrow, so it is listed where you made it; on Active it starts today.

### Holidays on My trips

From v0.13.7 the top of My trips gets its own picture and greeting on the days of Ramadan, Eid
al-Fitr, Eid al-Adha, Mawlid, Christmas and Easter. A trip's page then has a thin pattern above
the next stop, and Trip Mode shows the greeting once every stop is done. It comes on the first
day and goes after the last one by itself; there is nothing to turn on or off, and the rest of
the app stays as it is.

From v0.13.9 the app also has a look for New Year, for the years it is turned on, and the logo in
the middle of the QR code you share is the one of the holiday on its days.

From v0.13.18 Isra and Mi'raj has its own look too, from 5 to 8 January 2027. When two holidays
share a day, the app shows one of them.

From v0.13.11 (Android) the icon on your home screen, the start screen (Android 12 and later) and
the logo on the welcome change together with the look, and go back after the last day. The icon
changes when you leave the app, never while you use it. With some home screen apps the icon you
placed may move or be removed when it changes; it is always in the list of all apps.

From v0.13.12 the start screen draws the logo, on the days of a holiday the one of that holiday.
Before Android 12 the logo stands still. The look, the icon and the start screen change at the
same moment: after you leave the app. So the first time you open the app on a holiday it can
still look ordinary, and the next time you open it all three are there. They go back in the
same way after the last day.

In v0.13.11 and v0.13.12 a fault kept the icon from changing, so these changes work from v0.13.13.

The first day of Ramadan or Eid can differ from one country to another. When it does, and
location is allowed, you see the days of the country you are in, once they were announced and
entered. Without location, the usual days are used. Close to a border the phone can take the
neighbouring country for yours.

### A trip's status

A trip is always in one of four states:

| State | Meaning |
|---|---|
| **Planned** | Created, not started yet. |
| **Active** | Started. Its reminders work. |
| **Paused** | Started, then paused. Its task reminders are off (see [Pausing a trip](#pausing-a-trip)). |
| **Finished** | Done. Moves to History and can't change any more. |

Opening Trip Mode starts a planned trip, or resumes a paused one.

**Starting a trip early.** A trip planned for a later day says so in the panel at
the bottom: "Planned for Sat, 14 Nov", "Start it to complete its tasks.", with a **Start
early** button.
The **More options** menu has **Start trip early** too. Completing a task, Finish, Trip
Mode, the map and the reminder alert on such a trip first ask **"Start this trip early?"**.
**Cancel** changes nothing; **Start now** moves the trip to Active and turns on its
reminders. A repeating trip started early counts for that day: finishing it plans the next
day after it.

Under a trip's title, a line says its state and when it is, for example "Planned · Mon,
9 Nov · 0 of 2 done". It changes as soon as the trip is started, paused, resumed or
finished.

### Edit or delete a trip

Open the trip and tap the **More options** menu (top right): **Suggest order**, **Pause
trip** or **Resume trip**, **Edit trip**, **Export and import** and **Delete trip**. Deleting asks first ("Delete this trip?") and can't be
undone.

### Delete several trips at once

On **My trips**, press and hold a trip, or tap **Select trips** at the top, to start
selecting. Tap trips to tick or untick them; the top bar shows how many are selected.
**Select all** ticks every trip in the section you are looking at, and **Deselect all**
clears them. The **Delete selected** button asks once ("Delete 3 trips?") and removes them all together; if
saving fails, nothing is deleted. The close button or **Back** stops selecting. Changing
section clears the selection, and a trip hidden by a search is left out (v0.10.8 and newer).

## Tasks

### Add a task

1. Open a trip and tap **Add task**. The form names the trip under its title.
2. Under **What do you need to do?**, write the task, for example "Buy medicine".
3. Pick the **place** on the map (see [Picking a place](#picking-a-place)).
4. Set the **Reminder radius**: how close you must be for the reminder, from 50 to 500 m, in
   steps of 10 m. A circle on the map shows it while you change it. A new task starts at
   300 m by car and 100 m on foot (see **Settings > Travel and maps**), so the reminder comes early
   enough while driving. 100 to 200 m suits most shops on foot; use more for big places
   such as a campus or a mall.
5. Choose **Remind me when I**:
   - **Arrive**: when you get to the place.
   - **Leave**: when you go away from it, for example "lock the car" or "take the receipt".
   - **Both**.
6. Optional: choose the tasks to **Do this after** (see the next section), and add **Notes**.
7. Tap **Save task**.

A trip lists its tasks as stops along a line, each with its place and its reminder radius. The
panel at the bottom shows the next stop with its distance, **Navigate** and **Complete**. Tap
a task to open its sheet: a map with its reminder circle, **Edit task**, **Delete task**,
**Navigate** and **Complete**. A task that waits for another shows **Complete (locked)** with
a lock instead.

### Completing a task

Use **Complete** in the task's sheet, on a reminder, in Trip Mode or on the Map tab.

- **Away from the place.** If the phone seems to be outside the task's radius, the app asks
  **"Complete *task* here?"** and says how far away you seem to be. With no position it
  says it can't tell that you are there. **Complete anyway** completes it; **Cancel** does
  not. Inside the radius nothing is asked.
- **Undo.** On a trip that is only yours, "*Task* completed" shows with **Undo** for 5
  seconds; Undo puts the task back to do. A shared trip has no Undo, since the others
  already see it, and **Finish** on a shared trip asks first.
- A quick double tap completes once.

## Tasks that wait for other tasks

In the task form, **Do this after** lists the other tasks of the same trip. Pick the ones that
must be done first.

- A task that waits for an unfinished task is **locked**. It shows a lock and
  "Opens after *task*", and its sheet shows **Complete (locked)**, which can't complete it.
- The first task you can do right now is marked **Next**.
- The app never lets you make a loop (A waits for B, and B waits for A, directly or through
  other tasks). Choices that would make a loop are not offered, and a caption says how many
  were left out and why.
- If a task it waited for was deleted, the card says "Waits for a task that is missing".

## Suggested order

When a trip that isn't finished has at least two tasks left, tap **Order** at the top
of the trip, or **Suggest order** in its **More options** menu.

- The app suggests a short visiting order by **road distance** between the places, by car
  or on foot as chosen in **Settings > Travel and maps**. A task always comes after the tasks it
  waits for.
- The note under the list says how the distances were measured: "Distances are by road.",
  by road and straight-line where there is no road data, or straight-line with the reason
  (offline with no roads saved for the trip, an area too large for road data, roads
  that couldn't be downloaded, or no way round an area to avoid). See [Road routes and directions](#road-routes-and-directions).
- Each row shows its number, what it waits for, and the distance to the next stop. The last
  row says "Last stop".
- **Use this order** saves it (done tasks stay at the top). **Keep my order** changes nothing.

The order is about distance only. GeoReminder never shows a time, an arrival time or a trip
duration.

## Picking a place

The place picker opens from the task form.

- The **pin stays in the middle**. Drag the map to move the place under it. A tap does
  nothing, so the place you found stays where it is; a double tap zooms in around the pin.
- **While you type** (v0.12.9 and newer), your saved places that match the words show at
  once, by name or address, also offline. From three letters, places from the map show
  under them once you stop typing for a moment. Tap one to move the pin there and fill in
  its name and address.
- **Search** (the search key on the keyboard) finds an address with OpenStreetMap's search.
  Results near the pin come first; choosing one moves the pin there and fills in the
  address.
- Your **frequent places** appear as chips under the search field. Tap one to use it.
- **Save as frequent place** saves the place you are on for next time. The icons show under the
  checkbox: the one you tap is saved at once and shows on the place's chip.
- A new place starts where the phone is (its last known position, then the first fresh
  one, unless you already moved the pin). Without a position it starts at the trip's place,
  or at Birzeit University. Changing a saved place keeps it under the pin.
- **Locate me** (the button at the top right of the map) moves the pin to where you are. Before the
  first fix it says "Finding your location…"; with location off or not allowed it says so
  and points to **Settings > Reminders and voice**. It works offline too.
- Without internet the map shows the roads and street names saved on the phone, and search may
  not find addresses. You can still move the pin and save the place. A "You're offline" banner
  says so.

## Frequent places

**Settings > Frequent places** lists the places you go to often: home, work, your pharmacy.

- **Add place** opens the map to add one, with a name and one of 22 icons.
- Edit a place to change its name, its icon or both. You can also delete places here (deleting
  asks first).
- Places saved before v0.13.5 keep the icon they had until you pick another.
- Two frequent places can't have the same name ("Home", "home" and " HOME " count as the same).
- A task keeps its own copy of the place. Renaming or deleting a frequent place later does not
  change tasks that already use it.

## The Calendar tab

The Calendar tab shows one month. Each day with a trip has a dot in the trip's colour, and
repeating trips show on every day they repeat. Today has a ring; the day you pick is filled.
A day with more than three trips shows three dots and "+N" for the rest.

- Under the month are the picked day's trips, with their time and how they repeat. The
  month and the list scroll together, so a busy day fills the screen; the picked day and
  **New trip** stay at the top while you scroll, so New trip never covers a trip. On a
  narrow phone with large text they take two lines. Tap a trip
  to open it.
- The arrows move a month back or forward. **Today** jumps back to today.
- **New trip** on the Calendar plans the new trip on the picked day.
- The week starts on the language's first day: Sunday in English, Saturday in Arabic.

## The Map tab

The Map tab shows the tasks of every active trip at once. Each trip has its own colour, and
its pins are filled with it. The icon on a pin says the task's state:

| Pin | Meaning |
|---|---|
| Number | Open, can be done now |
| Larger, with its name under it | The trip's next task |
| Lock | Waits for another task |
| Tick | Done (faded when every trip is shown) |

- Tasks not done yet show their reminder circle in the trip's colour. The map frames all
  the pins.
- With more than one active trip, a row at the top picks **All trips** or one trip. Each
  chip shows its trip's colour, so the row is also the key to the pins. With one active
  trip there is no row and the title is the trip's name.
- With **All trips** shown, the card under the map says how many trips there are and how many tasks
  are left, until you tap a pin.
- Tap a pin to see the task below the map, with its trip's name, **Complete** and
  **Navigate**. Tap the map beside the pins to let go of the task. Navigate opens a navigation screen inside the app: the map follows you
  along the road route like a car's maps app, zoomed in to street level, turned so the road
  you are on points up and with you low on the map so more of the road ahead shows. While
  you move, your dot is an arrow pointing up; stopped, the map keeps the way it was turned.
  The next turn and its distance are at the top and the distance left at the bottom, and
  each turn is spoken ahead of it and again at it. The speaker button turns the spoken turns
  off and on. Dragging or zooming the map stops following; the my-location button comes
  back to the close, turned view. Complete works from there too.
- **Spoken turns on the Map tab.** With a road route to a task drawn, the Map tab says its
  next turn while you move, as Navigate does. The speaker button in its title bar turns this
  off and on. While Navigate or Trip Mode is open, only that screen speaks.
- **Route to a task.** Tap the pin of a task you can do now. With your position known, the
  map draws the road route from you to it, with its length ("2.2 km by road"). Tap the note
  for the turn-by-turn steps. See
  [Road routes and directions](#road-routes-and-directions).
  A locked task says what to complete first, and **Show task** opens it.
- With no active trip, the map still shows, with "No active trip" and **Go to trips**.
- **Your position.** A blue dot shows where the phone is, with a light circle as wide as the
  GPS accuracy. A blue cone on the dot points the way the phone faces (lying flat or held
  up); while you drive or cycle it follows the road instead. A phone without a compass
  shows the dot without a cone.
- The map starts at the phone's last known position, so the dot shows at once.
- The button at the bottom right moves the map to the dot and keeps it on you as you move,
  until you drag the map. Before the first position it says it is still looking and goes
  there once a position comes; with location off or not allowed it shows a crossed-out icon
  and points to Settings > Reminders and voice.
- With no active trip the map moves to you once, when it first knows your position. With a
  trip it stays framed on the pins until you press the button. The map stays north-up.
- Location and the compass run only while the Map tab is on screen.

The map is OpenStreetMap. "© OpenStreetMap contributors" in the corner opens its copyright
page.

## Road routes and directions

GeoReminder finds the shortest way by road itself, on the phone. It uses it in three places:
the suggested order, the route line on the Map tab, and Trip Mode.

**Map squares.** Roads come from OpenStreetMap, built once a month into map squares of one
degree (about 100 km) and hosted free on this repository's GitHub releases. The app
downloads only the squares it needs and keeps them on the phone, where they work offline:

- **Around you**, by themselves: every road within 250 km (about 50 MB, up to
  100 MB). **Settings > Travel and maps > Maps around you** shows their size; **Delete** removes them,
  and they download again the next time the app knows where you are.
- **For a route**, the first time it is in a new area: the note says "Downloading roads and
  finding the route…" meanwhile.
- **For a task far away**: the note says "This trip's map isn't on the phone". Tap it, and
  the app says how big the trip's map is (the main roads along the way and every road
  around the task) and asks once whether to download it. Walking at the task then works
  offline too.

**Settings > Travel and maps > Download on mobile data** is on by default; turned off, maps
download only on Wi-Fi. The app looks for a newer
road map once a day (every 30 days before v0.13.4).

Until v0.11.5 the app had separate offline road maps of the West Bank and Gaza and of
Jordan, and downloaded roads elsewhere from public road servers. From v0.11.6 the squares
replace both, and the old road maps are deleted once the squares are in use, freeing their
space.

**Better routes by car.** Routes obey "no left turn", "no U-turn" and "only straight on"
signs from OpenStreetMap, keep to main roads instead of winding through alleys, and prefer
fewer turns when two ways are about as long. On foot, footways come first and the signs do
not apply. The distance shown is always the real length of the route.

**The route line.** A solid line along the roads, with its length: "2.2 km by road". When
there are no roads to use, the line is straight and dashed, and the note says why:

| Note | What it means |
|---|---|
| Offline, and no roads saved here | No connection and nothing saved for this area. Tap to try again. |
| Couldn't download the roads | The map squares could not be downloaded. Tap to try again. |
| Too far apart for road data | The places are so far apart that even their main roads are too much to download. |
| This trip's map isn't on the phone | The task is far away. Tap to see the size of its map and download it. |
| No road data here | The map has no roads in this spot. |
| No road route found | The roads there do not join the two points. |

Each of these still shows the straight-line distance.

**Places off the roads** (from v0.13.3). When the task, or the place you start from, is far from
any road (up to 50 km), the route goes by road as near as it can, and the rest is a dashed
straight line: "248 km by road, then 1 km with no road". The dashed part is not a path to
follow: look at the land before you leave the road.

**Directions.** Tap the note under the route to see the steps, each with its distance:
"Start on Main Street", "Turn left onto Station Road", "Reach Pharmacy". Street names are
shown in the app's language where the map has them.
A roundabout is one step with the exit to take, shown with a roundabout sign and spoken
the same way: "At the roundabout, take the 2nd exit onto Main Street" (in Arabic "عند
الدوّار، اسلك المخرج الثاني").

**New route.** If you leave the route by more than 50 m, the app finds a new one from where
you are.

**By car or on foot.** **Settings > Travel and maps** picks **By car** (the default) or **On foot**.
By car, one-way streets are followed; on foot they are not, footpaths and steps count and
motorways do not. The route, the directions and the suggested order follow the choice. On
foot the route is drawn as dots and its note says "on foot" with a walking figure; by car
it is a solid line that says "by road".

Distance only: there is no travel time or arrival time anywhere.

## Setting up reminders

Reminders need a few permissions. The first time you open the app, it walks you through them
straight away, one step at a time. Every step can be skipped, and the app works either way.
This happens once; later, **Settings > Reminders and voice > Reminder setup** has the same steps:

1. **Location, all the time.** The phone first asks for "While using the app", then for "Allow
   all the time". Android and iOS only allow that order. "All the time" is what lets reminders
   work while the app is closed. From v0.13.18 the phone's **Location Accuracy** must be on too:
   if it is off, this step says so and opens the phone's location settings.
2. **Notifications**, with a preview of what a reminder looks like.
3. **Battery checklist**: set the app's battery use to **Unrestricted** and, if your phone puts
   unused apps to sleep, keep GeoReminder off that list in its battery settings. **Open phone settings** goes straight to the right page.
4. **Connect to your car** (optional): see [Connecting to your car](#connecting-to-your-car).

A permission you already gave is skipped. **Not now** moves to the next step. If you refused a
permission for good, the button opens the phone's settings instead, and the screen checks
again when you come back. Why each permission is needed: [Permissions and privacy](privacy.md).

**Is this trip ready?** Under a trip's stops, one line says what would stop its reminders,
the first that applies: location is off, location is not allowed all the time,
notifications are off, or "2 tasks will not remind you yet" (past the
phone's limit of watched places; open the app again when you are closer). With nothing in the way it says **"Reminders are on for this trip."**
Tapping the line opens these setup steps, and it checks again when you come back. It never
promises when a reminder will come.

## Reminders

- Arriving at a task's place shows **"You arrived at Pharmacy"** with the trip's name.
  Expanded, it says for example "Saturday errands · Task 1 of 5", with **Later** and
  **Complete**.
- A task set to remind on leaving says **"You left Pharmacy"** when you leave, once you were there.
- **Each visit reminds once.** Staying at the place does not repeat it; leaving and coming
  back reminds again.
- **Complete** completes the task from the notification. If the phone seems to be away from
  the place, it opens the alert to ask first. **Later** just closes it.
- Tapping the reminder opens a **full-screen alert** that names the task first, then says whether
  you arrived at the place or left it, with the trip, **Complete** and **Later**. On Android it also opens over the lock screen; only the alert shows there, the
  rest of the app still needs the phone unlocked.

**Locked tasks.** Arriving at a locked task still reminds you: **"Locked: complete *task*
first"**, with only **Later**. The full-screen alert explains why and offers **Go to *task***.
If that task gets completed while the alert is open, the alert switches to Complete.

**Which trips remind.**
- Unfinished tasks of trips in the **Active** tab remind.
- Trips planned for a later day remind from the start of their day, even if you don't open the
  app. Before their day, reaching one of their places says nothing.
- Paused trips give one "resume" reminder instead (next section).
- Finished trips never remind. A reminder left over from a trip you have finished does nothing.

**How many places.** Android watches up to 100 places per app, iOS up to 20. If your trips
have more tasks than that, the ones you can do now come first, nearest first, then locked
ones, then paused trips, then trips planned for later days.

**After a restart.** Reminders come back by themselves after the phone restarts or the app
updates.

Reminders work offline: geofencing uses the phone's own location and needs no internet.

**Said out loud** (Android). **Settings > Reminders and voice > Speak reminders** is off at first. When it is on
and the phone plays through a car stereo or other Bluetooth audio, an arrival reminder is
also said: "You arrived at Pharmacy. Saturday errands." A locked task
says what to complete first. It works with the app closed, is said once per visit, in the
language of the voice picked in **Settings > Reminders and voice > Trip Mode voice** (the app's language with
none picked). The switch under it, **Only in the car**, is on at first: on the phone's own
speaker nothing is said. Turn it off to hear arrivals on the phone's speaker too. Leaving
is never said; the notification shows either way. A
car connected only by USB is not counted as Bluetooth audio. iPhones don't tell an app
where its sound goes, so the switch is not shown there.

**Notification sound** (Android, from v0.13.2). **Settings > Reminders and voice > Notification
sound** picks **Short modern notification** (the default), **Firm tactile click** or **The
phone's own sound**, for arrival reminders, trip days and app updates. Tapping one plays it.

## Trip-day reminders

On the day of a trip, a notification shows the trip's title and **"Planned for today at
9:30 AM"**, at the trip's time, or **"Planned for today"** at 8:00 for a trip with no time.
Tapping it opens the trip.

- They come even when the app is closed, and after the phone restarts.
- A repeating trip has its next three days planned; more are added as the app is used.
- Moving, finishing or deleting the trip cancels them.
- Android may show one a few minutes late while the phone is idle.
- They have their own notification channel, **Trip days**. You can turn it off in the phone's
  notification settings for GeoReminder without touching the arrival reminders.
- After a change of time zone they follow the new one once the app has been opened.

## Pausing a trip

Use **More options > Pause trip** on a started trip when you want a break from its reminders.

- A paused trip shows **Paused** on My trips, and its screen says "Arriving at a stop
  only reminds you to resume." with a **Resume** button.
- Its task reminders stop. Instead, reaching one of its places shows one reminder:
  **"Don't forget your trip: Saturday errands"**, "It is paused. You are near Pharmacy.", with
  **Later** and **Resume**. It comes once per arrival.
- **Resume** resumes the trip and opens it. **More options > Resume trip** does the same.

## Trip Mode

Trip Mode is one large screen made to be read at a glance, for example while someone drives.

**Open it** with **Trip Mode** at the top of a trip's screen. This starts a
planned trip, or resumes a paused one.

- **The next turn** is at the top, with how far it is ("120 m", "Turn left onto Main Street").
- **The next stop** is in the panel at the bottom: the next task you can do now, in the
  suggested order, with its distance ("1.2 km") and its reminder radius. The task's note
  stands beside the distance in small text; drag a long note up or down to read all of it.
- **Route.** Between them, a map shows the road route to the stop with its length ("1.4 km by
  road"). Tap that note for all the steps. See [Road routes and directions](#road-routes-and-directions).
  - The map follows you like a car's maps app: zoomed in to street level, turned so the
    road you are on points up, and with you low on the map so more of the road ahead shows.
    Your dot is an arrow from the start: while you move it points the way the GPS says you
    go, and standing still it points the way the phone points until you set off.
  - Dragging or zooming the map stops following and shows a re-centre button. Three
    seconds after your last finger lifts, the map is back on your arrow by itself, close in
    and turned the way you go; the re-centre button comes back at once.
  - Offline, the map keeps showing the parts already seen. Everywhere else within 250 km it
    draws the roads and street names from the road data on the phone, without buildings, shops
    or town names. The usual map comes back with the connection.
  - The next turn shows only after you have passed the current one.
  - While the phone looks for your position it says "Finding your location". Without location
    it says "Location unavailable" and still works.
  - A locked stop says what it waits for.
- **Complete** completes the stop and moves to the next one.
- When every stop is done it says so, for example **All 4 stops done**, with **Finish trip**.
- **End Trip Mode** closes the screen. The trip stays active.

**Spoken prompts.** Trip Mode speaks through the phone's own voice:

- a new next stop with its distance: "Next stop: Pharmacy, 300 metres."
- each turn twice: ahead of it ("In 300 metres, turn left onto Main Street."), about 300 m
  before it by car or 60 m on foot, and again at it ("Turn left onto Main Street."). The
  distances are measured along the route. A turn is said once, even when the route is
  worked out again.
- entering a stop's radius, once, with how far it is: "You are 300 metres from Pharmacy."
- reaching a stop, within 50 m of it, once: "You are at Pharmacy."
- a locked stop, and what it waits for
- the end of the trip: "All stops done."
- on a shared trip, a task someone else completed: "Adam completed Bank." This also shows in
  writing at the bottom of the screen, so it works with the voice off.

With an Arabic voice, Trip Mode says all of these in Arabic ("المحطة التالية: البنك، 400
متر."), with Western digits. Names you type are read as typed. A name in the other
language is said in that language: an Arabic task name in an English sentence is said by an
Arabic voice, and an English name in an Arabic sentence by an English one. With a voice
picked in Settings, that voice has the same gender: a female English voice goes with the
female Arabic voice, and a male one with the male one.

**Choosing the voice.** **Settings > Reminders and voice > Trip Mode voice** offers two voices for English and
two for Arabic: a male voice and a female voice, "English 1 (male)", "English 2 (female)",
"Arabic 1 (male)" and "Arabic 2 (female)". If only one of them is installed, only that one
is listed. With a speech engine other than Google's, the first two voices are listed as
"English 1" and "English 2" without a gender. Each language's list starts with the phone's
default voice. You pick **one** voice for both languages, and Trip Mode speaks its
language: an Arabic voice speaks Arabic even with the app in English. Until you pick one,
the phone's default voice for the app's language is used. A voice changed during a trip is
used from the next sentence. **▶** plays a sample without picking; the row
playing says "Playing…" and its button stops it. Tap the row to pick. Only voices installed on the phone that work offline are listed. If there is
no Arabic voice, the screen says to add one in the phone's text-to-speech settings.

**Voice on** at the top turns the voice off until you leave Trip Mode. When the phone is
connected to the car, the voice plays through the car's speakers like any phone audio.

Please don't use the phone while driving. Trip Mode is designed so that a passenger, or the
voice, can do the work.

## Connecting to your car

Android only. In **Settings > Reminders and voice > Reminder setup**, the optional step **Connect to your car** asks for
Android's "Nearby devices" permission. GeoReminder uses it only to notice that your car
connected, never to look for other devices. **Skip** keeps everything else working.

When your phone connects to the car by Bluetooth, GeoReminder asks
**"Start Trip Mode for Saturday errands?"** with **Not now** and **Start**.

- It offers the trip under way (active or paused), otherwise a trip planned for today, and only
  one with a task still to do.
- Each trip is offered once while the app is open; **Not now** is not asked again.
- Nothing is offered while Trip Mode is already open, and the question closes by itself if the
  car disconnects.
- Trip Mode shows a car icon while the car is connected.

The offer works while GeoReminder is running (in front or in the background). It does not
start a closed app. See [Troubleshooting](troubleshooting.md#my-car-is-not-noticed) if your car
isn't noticed.

## Sharing a trip

Sharing needs an internet connection. Everything else in the app keeps working without one.

### Your nickname

The first time you share or join a trip, the app asks for your nickname (up to 30
characters), when sharing on the same page. It is what the other people on the trip see. There is no account, email or
password: behind the nickname the app signs in anonymously, and it remembers you after a
restart.

### Share one of your trips

1. Open the trip and tap **Share** at the top.
2. The screen explains what sharing does, and that the tasks can't be edited after it. Tap
   **Share this trip**.
3. You get a **Trip code** of six letters and digits, for example `6F4BFA`, with **Valid for**
   counting down from 10 minutes.
   - **Copy code** copies it so you can send it in a message.
   - **New code** makes a fresh one, for example when it has run out ("Expired. Make a new
     code.").
   - The **QR code** under it holds the same code. Someone next to you can scan it with
     **Scan code** in GeoReminder instead of typing. It goes away when the code runs out.
4. **People** lists everyone on the trip, owner first, and marks you and the owner.
   Someone who joins appears here by themselves within a few seconds while the screen is
   open. If the connection dropped, tap the refresh button beside it.

A trip can have up to **10 people**, you included. You can share up to **50 trips** at a time.

**The tasks of a shared trip can't be changed or deleted**, so everyone keeps the same tasks.
Completing tasks works for everyone (see
[Doing a shared trip together](#doing-a-shared-trip-together)), and from v0.13.17 new tasks can
be [added](#adding-tasks-to-a-shared-trip). Stop sharing to edit the trip again. Tap **Share**
again at any time to see the code and the people.

### Join someone's trip

1. Ask the person who shared it for the code.
2. On **My trips**, tap **Join** at the top.
3. Type the code into the six boxes, or tap **Paste code**: it finds the code in a copied
   message such as "Join my trip: 08CB43". Arabic digits are read as 0 to 9. On Android you
   can also tap **Scan code** and point the camera at the QR code on the other phone: the code
   is filled in and used at once. The app asks for the camera the first time.
4. The trip is saved on your phone, marked **Shared**.

What can go wrong, and what the app says:

| Message | What to do |
|---|---|
| "That code is wrong or has expired." | Check the code, or ask for a new one. Codes work for 10 minutes. |
| "This QR code is not for a trip." | Scan the one on the **Share trip** page of the other phone. |
| "The camera is not allowed" | Tap **Allow camera**, or go back and type the code. |
| "This trip is full. A shared trip has room for 10 people." | A shared trip holds at most 10 people. |
| "Too many wrong codes. Wait at least 10 minutes, then try again." | Wait, then try again; the code you typed stays. It comes after 10 wrong codes in 10 minutes or 50 in a day. |
| You're offline | Connect and try again. Nothing changed. |
| "Sharing is starting" | Your phone is online, but the server isn't answering yet. Wait a moment, then try again (see [Troubleshooting](troubleshooting.md#sharing-is-starting)). |

### Doing a shared trip together

Everyone on the trip can complete its tasks, in all the usual ways (the trip screen, a
reminder, Trip Mode, the Map tab).

- **Live.** When someone completes a task, it turns done on every other phone within a few
  seconds while the app is open there, with no refresh. Tasks that were waiting for it unlock
  for everyone.
- **Catching up.** A phone that was closed or offline gets what it missed when the app
  opens, comes back to the front, reconnects, or when you open the trip.
- **Locked for everyone.** A task that waits for others can't be completed until they are
  done, on any phone. The sharing server checks this too.
- **Same task, same time.** If two people complete the same task at about the same moment,
  the first completion is the one every phone keeps.
- **No connection?** Complete the task anyway. It shows as done on your phone straight
  away, and the app sends it when the connection is back, when the app comes back to the
  front, or after a restart. Tasks that others wait for are sent first.
- **Weak signal?** Complete waits at most five seconds for the server. After that the task
  is done on your phone, Trip Mode moves on, and the others see it once your phone reaches
  the server again.
- **Who did it.** Each done task shows **Done by** and the nickname of the person who
  completed it on the right of its card, or **Done by you** for your own. The names stay
  after sharing stops.
- **In Trip Mode.** When someone else completes a task while Trip Mode is open, Trip Mode
  says it, for example "Adam completed Bank.", and shows the same line at the bottom of the
  screen. Tasks already done when Trip Mode opened are not announced again.

The next three parts are new in v0.13.17. Everyone on the trip needs that version to see and use
them.

### Adding tasks to a shared trip

The person who shared the trip can tap **Add task** at any time. The task arrives on the other
phones with the name of who added it. To let the others add tasks too, turn on **Members can add
tasks** on the **Share** screen; it is off at first.

- An added task can't be changed or deleted afterwards.
- A phone with the app closed gets the task, and its reminder, when the app is opened.
- Adding needs an internet connection.

### I'm on it

Tap **I'm on it** to say a task is yours: on the task in the trip, or in Trip Mode in the box of
the next turn. Everyone sees your name on it, and nobody else can take it or complete it. Trip
Mode leads you to your own task, or to one that is free.

Tap **I'm not on it any more** to give it back. The person who shared the trip can also take
someone off a task.

### Show me

In Trip Mode of a shared trip, tap **Show me** to let the others see you on their map, with your
name and your distance from the next task. It never shows a travel or arrival time.

- It is off at first, and only you can turn it on, once for a trip.
- It works only while Trip Mode is open on your screen. Closing Trip Mode, or tapping it again,
  removes you from the map.
- Only your latest place is kept, never a history. Without a connection, nobody can see it after
  10 minutes.

### Stop sharing

On the code screen, **Stop sharing** at the bottom asks first and names who will lose access.

- After it, the others lose access, the old code stops working, and the trip stays on your
  phone as a normal trip you can edit again, with what is already done.
- The others' phones notice the next time they sync (opening the app or the trip). There,
  the trip also becomes a normal trip of their own, with their completions kept.
- You can share it again later; it gets a new code.
- If stopping fails (offline, or sharing is still starting), the trip stays shared and you can try again.
- Only the person who shared the trip can stop sharing it.

### What sharing does not do yet

- Changes arrive live only while the app is open. A closed phone catches up when it opens.
- A task completed offline doesn't say it is still waiting to be sent; it just shows as done.
- Nobody can leave a trip or remove one person. Stop sharing removes everyone.

Your position is not uploaded unless you turn on [Show me](#show-me). What is uploaded is listed in
[Permissions and privacy](privacy.md#sharing-a-trip).

## Finishing a trip and History

When every task is done, **Finish trip** appears on the trip's screen. Tapping it shows "Trip
finished. Find it in History". A finished trip is read-only: it can't be edited, its tasks
can't change, and its reminders stop.

### Finding a finished trip

- **Search finished trips** at the top of History looks in trip titles, task titles and
  place names: "library" finds the trip with a task at the library. In Arabic, diacritics
  and tatweel are ignored. The **x** clears it.
- The filters under it: **All**, **All done**, **Not all done** (finished with tasks left)
  and **Shared**. They work together with the search.
- When nothing matches, History says **No trips match**; **Clear filters** shows them all
  again.

### A finished trip

Each done task is struck through and says when it was done, for example "Done Sat, 7 Nov,
9:30 AM" (24 hour if the phone uses it). On a shared trip it also says who did it. The
**More options** menu has only **Export and import** and **Delete**.

## Moving a trip with a file

A trip can be saved as a file, kept as a copy or sent to someone, and imported on any
phone with GeoReminder. Open the trip and tap **More options > Export and import**.

**Save as file** opens the phone's own Save picker with the trip's title as the name, for
example `Saturday errands.georeminder`. Pick a folder and save: "Trip saved as a file."
Send the file the way you send any file.

**Import a trip** is on the same screen and in **Settings**.

1. Tap **Choose files** and pick one or more `.georeminder` files. On Android you can tap
   **Choose folder** instead: the app reads every `.georeminder` file in that folder and in
   the folders under it (four levels down, up to 500 files).
2. The trips are listed with their task counts. With more than one file the list is headed
   "Trips in N files" and each trip shows its file. **Add files** and **Add folder** add
   more to the same list. Tick the ones to add.
3. Tap **Import**: "Saturday errands is now in your trips." **View trip** opens it.

- A trip that is already on this phone says **Already on this phone. Importing adds a
  copy.** and starts unticked. Ticking it adds a second copy; the first is not changed.
- An imported trip is a trip of this phone. If it was shared, it is not shared here; the
  names of who did each task are kept. It gets new ids, like a trip made on this phone, so
  it can be shared from here (v0.10.8 and newer; a trip imported with an older version
  can't be shared: delete it and import the file again).
- A trip that is in two of the chosen files is ticked only once; the second copy says
  **Also in another chosen file** and can still be ticked.
- Among several files, the ones that are not trip files or are damaged are named in a box
  at the top and left out; the others still import. A folder with no trip files says so.
- Android's folder picker does not allow the Download folder itself; choose a folder
  inside it.
- A single file that is not a trip file, or is damaged, says **Couldn't import this file**, with
  **Choose another file**. A file from a newer version asks you to update the app. Nothing
  is added.
- No storage permission is asked for, and nothing is uploaded: the phone's pickers give
  the app only the files or folder you choose.

## About, terms and your data

**Settings > About and help** has:

- **About GeoReminder**: the version, what the app is, the OpenStreetMap credit with its
  copyright page and the Open Database License, and the open-source licences.
- **Terms of use** and **Privacy**, in English and Arabic. The privacy notice says what the
  app keeps, where, and how to remove it (the same as [Permissions and privacy](privacy.md)),
  including the install count: see [Counting installs](privacy.md#counting-installs).
- **Report a bug** (from v0.12.4), below.

**App updates** (Android, see [The main screens](#the-main-screens)) and **Delete all my data**
(below) are on the Settings page itself.

### Report a bug

**Settings > About and help > Report a bug** sends a problem you found to the GeoReminder team.

1. Write what happened, and what you expected, in the box (up to 4000 characters).
   **Send** stays off until there is some text.
2. Optional: **Add photos or videos** opens the phone's picker. Add up to 5, each up to
   50 MB. Each one shows its name and size; the cross removes it.
3. Tap **Send**. A bar shows the files going up, then the report. When it is done the
   screen closes and says thank you.

- If it can't be sent, for example with no connection or while the server wakes up, the
  screen says why and keeps your text and files. Tap **Send** again: the same report goes
  out once, not twice.
- Going back with text or files not sent asks before throwing them away.
- A phone can send at most 5 reports a day.
- What is sent, and who can read it: see [Reporting a bug](privacy.md#reporting-a-bug).

### Delete all my data

**Settings > Delete all my data** asks first ("Delete all your data?"); **Delete
everything** goes ahead and **Keep it** deletes nothing. It removes, in this order:

1. **On the sharing server:** the trips you shared, your place on the trips you joined, and
   your name on the tasks you completed there (they stay completed for the others). Your
   nickname is forgotten and you are signed out.
2. **On the phone:** every trip and task, the frequent places, every reminder, alarm and
   notification, the map squares around you, the settings and every saved file, backups
   included.

From v0.12.4 it first deletes the bug reports you sent, with their photos and videos, and
from v0.12.5 it removes this phone from the install count.

The app then opens on an empty **My trips**, in the phone's language, as on a new install.

- It needs an internet connection. Offline, nothing is deleted and the app says so, so
  nothing is left behind on the server.
- If a step on the phone fails, the others still run and the app says "Some of your data
  couldn't be deleted from this phone. Try again."; trying again finishes the job.
- Trip files you exported are yours and are not touched: delete them in the **Files** app.
- It cannot be undone.

## What is not in the app yet

These are being built now; see the [roadmap](roadmap.md):

- Leaving a shared trip.
- The iPhone download.
