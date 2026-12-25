#!/usr/bin/env bash
# Downloads and cuts the regions of a list (id<TAB>url) into pieces/<name>, and writes the
# ids it cut to done-<name>.txt. Used by world-roads.yml.
#
# Some GitHub machines cannot reach Geofabrik at all. After a region that would not
# download, the machine gives up: the regions left are taken by the next machine.
set -uo pipefail
list="$1"
name="$2"
mkdir -p "pieces/$name"
: > "done-$name.txt"
while IFS=$'\t' read -r id url; do
  echo "::group::$id"
  if ! curl -fsSL --connect-timeout 30 --retry "${RETRIES:-3}" --retry-delay "${RETRY_DELAY:-60}" \
    --retry-all-errors -o in.osm.pbf "$url"; then
    echo "::endgroup::"
    echo "::warning::$id did not download, the regions left go to another machine"
    break
  fi
  if osmium tags-filter in.osm.pbf w/highway r/type=restriction -o roads.osm.pbf --overwrite \
    && osmium cat roads.osm.pbf -f opl,add_metadata=false -o roads.opl --overwrite \
    && ./squares split roads.opl "pieces/$name"; then
    ls -l in.osm.pbf roads.osm.pbf
    echo "$id" >> "done-$name.txt"
  else
    echo "::warning::$id was not cut"
  fi
  rm -f in.osm.pbf roads.osm.pbf roads.opl
  echo "::endgroup::"
  # One download at a time, with a pause between regions.
  sleep "${PAUSE:-5}"
done < "$list"
gzip -1 "pieces/$name"/*.opl 2>/dev/null || true
du -sh pieces
echo "Cut $(wc -l < "done-$name.txt") of $(wc -l < "$list") regions"
