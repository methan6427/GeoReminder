# Install GeoReminder

[Back to the README](../README.md)

- [Android](#android)
- [Updating](#updating)
- [Removing the app](#removing-the-app)
- [iPhone](#iphone)
- [Checking the download](#checking-the-download)

## Android

**You need:** Android 7.0 or newer, and Google Play services (almost every Android phone sold
with the Play Store has it). The phone's geofencing, which the reminders rely on, comes from
Google Play services.

1. On your phone, open the [latest release](https://github.com/methan6427/GeoReminder/releases/latest).
2. Under **Assets**, tap `georeminder-v<version>.apk` (for example `georeminder-v0.13.15.apk`).
3. Open the downloaded file, from the browser's download message or from the **Files** app.
4. Android asks whether to allow installs from this source the first time. Tap **Settings**,
   turn on **Allow from this source** for your browser or file manager, then go back.
5. Tap **Install**. If Google Play Protect asks about an unknown app, choose
   **Install anyway**. The app is not on the Play Store yet, so Play Protect does not know it.
6. Open **GeoReminder**. To get reminders, go to **Settings > Reminders and voice > Reminder setup** and follow the
   steps (see the [user guide](user-guide.md#setting-up-reminders)).

After installing you can turn **Allow from this source** off again.

### The release key

From v0.10.5 on, every APK is signed with the same GeoReminder release key, so each new
version installs over the old one and keeps your trips. Up to v0.10.4 each release was
signed with a different debug key.

**Coming from v0.10.4 or older:** Android refuses to install v0.10.5 over it ("App not
installed" or "conflicts with an existing package"), because the keys differ. Do this once:

1. In the old app, open **Trips**, open each trip you want to keep and save it as a file
   (see [Moving a trip with a file](user-guide.md#moving-a-trip-with-a-file)).
2. Uninstall the old app (this deletes its trips).
3. Install v0.10.5 as above.
4. Import the trip files in **Settings > Import a trip**.

After that, updates need no uninstall.

## Updating

**From inside the app (v0.10.5 and newer).**

1. When you open the app, or come back to it, and a newer version exists, a pop-up says so.
   Tap **Update**, or **Later** to be told again the next time you open the app. You can also
   open **Settings > App updates** at any time. A notification says so too, once for each
   version. With the app closed it looks about every 15 minutes, though Android can make that
   later. From v0.13.13 it also looks while the phone sleeps, if the app's battery use is
   unrestricted. After you force-stop the app it does not look until you open it. Tap it to open App updates. This needs notifications to be allowed for GeoReminder.
   Versions before v0.13.8 look less often: open **Settings > App updates** there.
2. The screen shows the installed version, the new one and its notes. Tap
   **Download and install**.
3. The first time, Android asks you to allow GeoReminder to install apps. The app explains
   this and opens the switch: turn on **Allow from this source**, go back, and tap
   **Download and install** again.
4. The app downloads the APK and shows how far it is. You can leave or close the app: the
   download goes on, and opening the app again picks it up instead of starting over (v0.10.7
   and newer). If the download ends while you are away, a notification says
   **GeoReminder … downloaded**; tap it.
5. The app hands the APK to Android, which asks **Do you want to update this app?** Tap
   **Update**. If Google Play Protect asks to scan the app first, let it scan. The app says
   when Android is waiting for you and while it installs, with a progress bar from the tap on
   Install (v0.13.2 and newer).
6. The app closes while Android installs the update. A notification then says **GeoReminder
   updated to version …**; tap it to open the app. Your trips, tasks, places and settings are
   kept, and reminders are set up again by themselves.

From v0.13.10 the app always says when there is a newer version. Older versions had a **Check for
updates** switch on the App updates screen; if it was off, the app stayed silent. If yours never
said that there is an update, open **Settings > App updates** once and install the newest version.

**By hand.** Download the new APK from
[Releases](https://github.com/methan6427/GeoReminder/releases/latest), open it and tap
**Update**. This works the same way.

Installing an **older** version over a newer one is refused by Android. Remove the app first
if you really need an older version (this deletes your trips).

## Removing the app

Hold the GeoReminder icon, tap **App info**, then **Uninstall**. This deletes all your trips,
tasks and places from the phone. GeoReminder keeps no copy anywhere, and from
v0.12.13 Android's own backup leaves the app out, so installing it again starts empty. To keep
your trips, make a backup in the app's Settings first. With v0.12.12 or older and Android's
backup to your Google account turned on, Android may restore the app's data.

## iPhone

There is no iPhone download yet. The iPhone version builds and runs on the iPhone simulator
and is being tested on a real iPhone now. Installing an app outside the App Store needs a Mac
and an Apple account, and an install with a free Apple account stops working after 7 days.
An iPhone download will be added here when it is ready. See the [roadmap](roadmap.md).

## Checking the download

Each release lists the file's SHA-256 checksum at the bottom of its notes. To check it on a
computer:

- Windows (PowerShell): `Get-FileHash georeminder-v0.13.15.apk -Algorithm SHA256`
- macOS or Linux: `shasum -a 256 georeminder-v0.13.15.apk`

The result must match the checksum in the release notes. From v0.12.14 the app makes this
check itself for updates it downloads.
