# Holiday looks

The app shows the look of a holiday on its days: a picture and a greeting at the top of
My trips. It reads these files from this folder, at most twice a day, so a look can be
changed without a new version of the app.

- `events.json`: the holidays, their days (`from` and `to` are both included), whether each
  is `on`, and its `revision`. When two are on the same day, the first in the list shows.
- `<holiday>/theme.json`: the greeting in English and Arabic (40 letters at most) and the
  colours. A text colour must have a contrast of 4.5:1 or more with the header colour.
- `<holiday>/header.png` (1344 x 576), `edge.png` (1344 x 30): 300 KB at most each.

After any change inside a holiday's folder, raise its `revision` in `events.json` in the same
commit. The app refuses the whole change when one file has a mistake, and keeps the last good
copy.
