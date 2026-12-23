#!/usr/bin/env bash
# Reads one row of `trips` from each Supabase project, so a free project never goes a week
# without database use and gets paused. Row-level security gives an anonymous caller an empty
# list, but the request still reaches the database. It changes nothing.
#
# Settings, from the environment: LIVE_URL and LIVE_KEY (required), SPARE_URL and SPARE_KEY,
# STAGING_URL and STAGING_KEY (each pair is skipped while both are empty). The keys are
# publishable keys, never secret ones. Answers and keys are never printed: this log is public.
set -uo pipefail

failed=0
ping() { # name url key required
  local name=$1 url=${2%/} key=$3 required=$4 body code
  if [[ -z "$url" && -z "$key" && "$required" != yes ]]; then echo "$name: not set up, skipped"; return; fi
  if [[ -z "$url" || -z "$key" ]]; then echo "::error::$name: its URL or key is not set"; failed=1; return; fi
  body=$(mktemp)
  # The key goes in through a config on stdin, so it is not on the command line.
  code=$(printf 'header = "apikey: %s"\n' "$key" | curl -sS -K - -o "$body" -w '%{http_code}' \
    --max-time 30 --retry 3 --retry-delay 10 --retry-all-errors \
    "$url/rest/v1/trips?select=id&limit=1" 2>/dev/null)
  if [[ "$code" == 200 && "$(head -c 1 "$body")" == "[" ]]; then echo "$name: the database answered"
  else echo "::error::$name: no answer from the database (HTTP $code). If it is paused, restore it in the Supabase dashboard."; failed=1; fi
  rm -f "$body"
}

ping live "${LIVE_URL:-}" "${LIVE_KEY:-}" yes
ping spare "${SPARE_URL:-}" "${SPARE_KEY:-}" no
ping staging "${STAGING_URL:-}" "${STAGING_KEY:-}" no
exit "$failed"
