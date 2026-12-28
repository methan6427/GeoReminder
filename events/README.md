# Holiday looks

The app shows the look of a holiday on its days: a picture and a greeting at the top of
My trips. It reads these files from this folder, usually twice a day at most, so a look can be
changed without a new version of the app.

- `events.json`: the holidays, whether each is `on`, its `revision`, and its usual days (`from`
  and `to` are both included). When two are on the same day, the first in the list shows.
- `<holiday>/theme.json`: the greeting in English and Arabic (40 letters at most) and the
  colours. A text colour must have a contrast of 4.5:1 or more with the header colour.
- `<holiday>/header.png` (1344 x 576), `edge.png` (1344 x 30): 300 KB at most each.
- `<holiday>/logo.png` (1024 x 1024, 300 KB at most, optional): the logo in the middle of the
  share code on the days of the holiday, from v0.13.9. Without it the everyday logo is used.

From v0.13.11 a holiday also changes the icon on the home screen. Android only allows icons that
are inside the app, so from that version a holiday whose icon is not inside the app does not show
at all: a new holiday needs a new version of the app. From v0.13.12 the same is true for the
drawn logo of the start screen, and the look, the icon and the start screen change together,
once the user has left the app. In the released v0.13.11 and v0.13.12 a fault kept the icon from
changing, so all of this works from v0.13.13.

To stop a holiday, set its `on` to `false`. Taking it out of the list is not enough: from v0.13.9
a phone then uses the copy inside the app.

After any change inside a holiday's folder, raise its `revision` in `events.json` in the same
commit. The app refuses the whole change when one file has a mistake, and keeps the last good
copy.

## New Year, once a year

The year is written in the New Year look. Before the next one, change it in both greetings of
`new-year/theme.json`, in `new-year/header.png` and in `new-year/logo.png`, raise the `revision`,
and add the new days.

## Which days a holiday shows

The days come from the GeoReminder server, looked at every time the app opens (once an hour at
most before v0.13.11), and can differ from one country to another. The phone works out by itself
which country it is in, and does not send its location for this. The days in `events.json` count
only when the server has none for that holiday, or was never reached.
