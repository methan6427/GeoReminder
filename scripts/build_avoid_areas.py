"""Builds avoid.json, the areas GeoReminder routes keep away from in the West Bank (SP11-C34).

Which places are settlements comes from Wikidata (CC0): items that are an Israeli
settlement (Q582706, or a subclass of it). Their outlines come from OpenStreetMap (ODbL):
the outlines tagged with the settlement or holding its place point, grown into the
residential outlines next to them that are nearer to it than to any other town. A
settlement OpenStreetMap has no outline for gets a circle of CIRCLE_METRES.

Each area gets the safety distance (--buffer, 500 m by default), except near a
Palestinian community (an OpenStreetMap place whose name is in Arabic): there the zone is
cut back KEEP_METRES around the community's point, so its roads stay usable. Where that
would leave the community closed in by the zone, the settlement's whole safety distance
is shortened instead. East Jerusalem is left out: its settlement compounds sit inside
Palestinian neighbourhoods, and a safety distance there would close them off.

A checkpoint is not a settlement. The main roads through the checkpoints in
OPEN_CHECKPOINTS stay usable although a settlement's safety distance reaches them: the
zone is cut open along those roads, up to the distance given there. The settlement
itself, and CLOSED_METRES around it, is never opened.

usage: python build_avoid_areas.py <region.osm.pbf> <wikidata.json> <out dir> [--buffer 500]

<wikidata.json> is the answer of avoid-settlements.rq from query.wikidata.org. Writes
<out>/avoid.json and <out>/avoid-report.json: how each settlement was matched, and the
places inside a safety zone, for a person to check. The areas are outlines only, with no
names: the app never draws them.
"""

import json
import math
import re
import sys

import osmium
import shapely
from shapely import wkb
from shapely.geometry import LineString, Point

WEST, SOUTH, EAST, NORTH = 34.85, 31.30, 35.62, 32.60
CIRCLE_METRES = 250
NEAR_METRES = 400
GROW_METRES = 120
SMALL_M2 = 100000
KEEP_METRES = 300
ZONE_SIMPLIFY_METRES = 20
MAX_AREA_KM2 = 8.0
SIMPLIFY_METRES = 10
# Checkpoints on main roads Palestinians use that a safety distance reaches: lat, lng, and
# how far along those roads the zone is cut open (as far as the settlements beside it reach).
OPEN_CHECKPOINTS = {
    "Za'atara": (32.1161, 35.2564, 3000),
    'Huwwara': (32.1780, 35.2734, 1500),
}
OPEN_NEAR_METRES = 150
OPEN_HALF_WIDTH_METRES = 45
CLOSED_METRES = 100
# Secondary roads stay out: near these checkpoints they lead to settlements.
MAIN_ROADS = {'trunk', 'primary', 'trunk_link', 'primary_link'}
TOWN_PLACES = {'city', 'town', 'village', 'hamlet'}

M_LAT = 110574.0
M_LNG = 111320.0
COS = math.cos(math.radians((SOUTH + NORTH) / 2))


def to_metres(lng, lat):
    return lng * M_LNG * COS, lat * M_LAT


def to_degrees(x, y):
    return x / (M_LNG * COS), y / M_LAT


def in_box(lng, lat):
    return WEST <= lng <= EAST and SOUTH <= lat <= NORTH


def read_wikidata(path):
    rows = json.load(open(path, encoding='utf-8'))['results']['bindings']
    items = {}
    for b in rows:
        q = b['item']['value'].rsplit('/', 1)[1]
        m = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', b['coord']['value'])
        if not m:
            continue
        lng, lat = float(m[1]), float(m[2])
        item = items.setdefault(q, {'q': q, 'label': b.get('itemLabel', {}).get('value', q),
                                    'lng': lng, 'lat': lat, 'dissolved': False})
        if 'dissolved' in b:
            item['dissolved'] = True
    return items


class Reader(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.places = []
        self.areas = []
        self.main_roads = []
        self.jerusalem = None
        self.factory = osmium.geom.WKBFactory()

    def node(self, n):
        if 'place' not in n.tags or not n.location.valid():
            return
        lng, lat = n.location.lon, n.location.lat
        if not in_box(lng, lat):
            return
        self.places.append({
            'id': n.id, 'lng': lng, 'lat': lat, 'place': n.tags.get('place'),
            'wikidata': n.tags.get('wikidata'), 'name': n.tags.get('name'),
            'name_en': n.tags.get('name:en'),
            'arabic': bool(re.search('[\u0600-\u06ff]', n.tags.get('name', ''))),
        })

    def way(self, w):
        if w.tags.get('highway') not in MAIN_ROADS:
            return
        pts = [to_metres(n.lon, n.lat) for n in w.nodes if n.location.valid()]
        if len(pts) < 2:
            return
        line = LineString(pts)
        for name, (lat, lng, open_metres) in OPEN_CHECKPOINTS.items():
            if line.distance(Point(to_metres(lng, lat))) <= open_metres:
                self.main_roads.append({
                    'checkpoint': name, 'line': line,
                    'road': w.tags.get('ref') or w.tags.get('name:en') or f'w{w.id}'})

    def area(self, a):
        tags = a.tags
        admin = (tags.get('boundary') == 'administrative' and tags.get('admin_level') == '8'
                 and tags.get('name:en') == 'Jerusalem')
        if not admin and tags.get('landuse') != 'residential' and 'place' not in tags:
            return
        try:
            shape = wkb.loads(self.factory.create_multipolygon(a), hex=True)
        except Exception:
            return
        if admin:
            self.jerusalem = shape if self.jerusalem is None else self.jerusalem.union(shape)
            return
        minx, miny, maxx, maxy = shape.bounds
        if maxx < WEST or minx > EAST or maxy < SOUTH or miny > NORTH:
            return
        self.areas.append({
            'osm': ('w' if a.from_way() else 'r') + str(a.orig_id()),
            'kind': 'place' if 'place' in tags else 'residential',
            'wikidata': tags.get('wikidata'), 'name': tags.get('name'),
            'shape': shape,
        })


def rings(shape, simplify_metres):
    """The outer rings of [shape] as [[lat, lng], ...], simplified on a flat map."""
    flat = shapely.transform(shape, lambda c: [to_metres(x, y) for x, y in c]).simplify(
        simplify_metres)
    polys = list(flat.geoms) if flat.geom_type == 'MultiPolygon' else [flat]
    out = []
    for p in polys:
        if p.is_empty:
            continue
        pts = list(p.exterior.coords)[:-1]
        if len(pts) < 3:
            continue
        ring = []
        for x, y in pts:
            lng, lat = to_degrees(x, y)
            ring.append([round(lat, 5), round(lng, 5)])
        out.append(ring)
    return out


def open_roads(main_roads, report):
    """The strips along the main roads through OPEN_CHECKPOINTS, on a flat map."""
    strips = []
    for name, (lat, lng, open_metres) in OPEN_CHECKPOINTS.items():
        at = Point(to_metres(lng, lat))
        reach = at.buffer(open_metres)
        roads = [r for r in main_roads if r['checkpoint'] == name]
        # Only the roads that join up with the one at the checkpoint, a metre of slack.
        clipped = shapely.union_all([r['line'].intersection(reach).buffer(1) for r in roads])
        parts = list(clipped.geoms) if clipped.geom_type == 'MultiPolygon' else [clipped]
        joined = [p for p in parts if not p.is_empty and p.distance(at) <= OPEN_NEAR_METRES]
        if not joined:
            sys.exit(f'no main road at the checkpoint {name}: not publishing')
        joined = shapely.union_all(joined)
        strips.append(joined.buffer(OPEN_HALF_WIDTH_METRES - 1))
        report['open_checkpoints'].append({
            'checkpoint': name, 'lat': lat, 'lng': lng,
            'roads': sorted({r['road'] for r in roads if r['line'].intersects(joined)})})
    return shapely.union_all(strips)


def main(args):
    if len(args) not in (3, 5):
        sys.exit(__doc__)
    pbf, wd_path, out_dir = args[:3]
    buffer = 500
    if len(args) == 5:
        if args[3] != '--buffer':
            sys.exit(__doc__)
        buffer = int(args[4])

    settlements = read_wikidata(wd_path)
    if len(settlements) < 100:
        sys.exit(f'only {len(settlements)} settlements from Wikidata: not publishing')
    reader = Reader()
    reader.apply_file(pbf, locations=True, idx='flex_mem')
    print(f'{len(reader.places)} place nodes, {len(reader.areas)} outlines', file=sys.stderr)
    if reader.jerusalem is None:
        sys.exit('no Jerusalem boundary in the extract: not publishing')

    # Wikidata's "dissolved" is not trusted alone (Modi'in Illit carries one): a
    # settlement OpenStreetMap still has a place for is kept.
    osm_qs = {p['wikidata'] for p in reader.places if p['wikidata']}
    settlement_qs = {q for q, s in settlements.items()
                     if (not s['dissolved'] or q in osm_qs)
                     and 'regional council' not in s['label'].lower()}
    node_by_q = {}
    for p in reader.places:
        if p['wikidata'] in settlement_qs:
            node_by_q.setdefault(p['wikidata'], p)

    def flat(shape):
        return shapely.transform(shape, lambda c: [to_metres(x, y) for x, y in c])

    def unflat(shape):
        return shapely.transform(shape, lambda c: [to_degrees(x, y) for x, y in c])

    outlines = []
    for a in reader.areas:
        m = flat(a['shape'])
        if m.area / 1e6 <= MAX_AREA_KM2:
            outlines.append({**a, 'm': m})
    foreign = [p for p in reader.places
               if p['place'] in TOWN_PLACES and p['wikidata'] not in settlement_qs]
    foreign_pts = [Point(to_metres(p['lng'], p['lat'])) for p in foreign]
    foreign_tree = shapely.STRtree(foreign_pts)
    # Outlines that hold a town that is not a settlement are never used, unless the
    # outline is tagged with the settlement itself.
    outlines = [o for o in outlines
                if o['wikidata'] in settlement_qs
                or len(foreign_tree.query(o['m'], predicate='contains')) == 0]

    communities = [p for p in reader.places
                   if p['arabic'] and p['wikidata'] not in settlement_qs]
    community_pts = [Point(to_metres(p['lng'], p['lat'])) for p in communities]
    community_tree = shapely.STRtree(community_pts)

    anchors = {}
    report = {'buffer_metres': buffer, 'settlements': [], 'left_out': [],
              'towns_inside_safety_distance': [], 'open_checkpoints': []}
    for q, s in sorted(settlements.items(), key=lambda kv: kv[1]['label']):
        node = node_by_q.get(q)
        lng, lat = (node['lng'], node['lat']) if node else (s['lng'], s['lat'])
        if not in_box(lng, lat):
            continue
        entry = {'q': q, 'label': s['label'], 'lat': round(lat, 5), 'lng': round(lng, 5),
                 'osm_node': node['id'] if node else None}
        if q not in settlement_qs:
            report['left_out'].append({**entry, 'why': 'dissolved or a regional council'})
            continue
        if reader.jerusalem is not None and reader.jerusalem.contains(Point(lng, lat)):
            report['left_out'].append({**entry, 'why': 'East Jerusalem'})
            continue
        anchors[q] = (entry, Point(to_metres(lng, lat)))

    # Each outline goes to the nearest place (a settlement or any other town) within
    # NEAR_METRES, or one tagged with the settlement or holding its point goes to it.
    parts = {q: [] for q in anchors}
    anchor_qs = list(anchors)
    anchor_tree = shapely.STRtree([anchors[q][1] for q in anchor_qs])
    for o in outlines:
        q = o['wikidata'] if o['wikidata'] in anchors else None
        if q is None:
            held = anchor_tree.query(o['m'], predicate='contains')
            if len(held):
                q = anchor_qs[held[0]]
        if q is None:
            near = anchor_tree.query(o['m'], predicate='dwithin', distance=NEAR_METRES)
            if not len(near):
                continue
            best = min(near, key=lambda i: o['m'].distance(anchors[anchor_qs[i]][1]))
            d = o['m'].distance(anchors[anchor_qs[best]][1])
            others = foreign_tree.query(o['m'], predicate='dwithin', distance=d)
            if len(others):
                continue
            q = anchor_qs[best]
        parts[q].append(o)

    # A settlement grows into the outlines within GROW_METRES of it that are nearer to
    # it than to any other town, until none is left.
    taken = {id(o) for got in parts.values() for o in got}
    for _ in range(30):
        grown = False
        shapes = {q: shapely.union_all([o['m'] for o in got]) for q, got in parts.items() if got}
        for o in outlines:
            if id(o) in taken or o['wikidata']:
                continue
            best, d = None, GROW_METRES
            for q, sh in shapes.items():
                dq = o['m'].distance(sh)
                if dq <= d:
                    best, d = q, dq
            if best is None:
                continue
            if len(foreign_tree.query(o['m'], predicate='dwithin', distance=d + GROW_METRES)):
                continue
            parts[best].append(o)
            taken.add(id(o))
            grown = True
        if not grown:
            break

    settled = {}
    for q, (entry, pt) in anchors.items():
        got = parts[q]
        if got:
            shape = shapely.union_all([o['m'] for o in got])
            entry['how'] = 'outlines ' + ','.join(o['osm'] for o in got)
            if shape.area < SMALL_M2 and entry['osm_node']:
                shape = shape.union(pt.buffer(CIRCLE_METRES, quad_segs=4))
                entry['how'] += f' and a circle of {CIRCLE_METRES} m'
        else:
            shape = pt.buffer(CIRCLE_METRES, quad_segs=4)
            entry['how'] = f'circle of {CIRCLE_METRES} m'
        settled[q] = shape
    closed = shapely.union_all(list(settled.values())).buffer(CLOSED_METRES)
    opened = open_roads(reader.main_roads, report).difference(closed)

    areas = []
    for q, (entry, pt) in anchors.items():
        shape = settled[q]
        entry['km2'] = round(shape.area / 1e6, 3)
        # A Palestinian community near it keeps its roads: the safety zone is cut back
        # KEEP_METRES around the community's point. Where that would leave the community
        # closed in by the zone, the settlement's whole safety distance is shortened to
        # stop KEEP_METRES short of it instead.
        near = list(community_tree.query(shape, predicate='dwithin',
                                         distance=buffer + KEEP_METRES))
        for i in near:
            entry.setdefault('near_communities', []).append(
                {'name': communities[i]['name_en'] or communities[i]['name'],
                 'metres': int(shape.distance(community_pts[i]))})
        own, zone = buffer, None
        if near:
            keep = shapely.union_all([community_pts[i].buffer(KEEP_METRES, quad_segs=4)
                                      for i in near])
            cut = shape.buffer(buffer, quad_segs=4).difference(keep)
            pieces = list(cut.geoms) if cut.geom_type == 'MultiPolygon' else [cut]
            if all(len(p.interiors) == 0 for p in pieces):
                zone = cut
                entry['zone'] = 'cut around ' + str(len(near)) + ' communities'
            else:
                for i in near:
                    d = shape.distance(community_pts[i])
                    own = min(own, max(0, int(d - KEEP_METRES) // 10 * 10))
        entry['buffer_metres'] = own
        whole = zone if zone is not None else shape.buffer(own, quad_segs=4)
        if whole.intersects(opened):
            zone = whole.difference(opened)
            entry['opened'] = 'main roads through a checkpoint'
        report['settlements'].append(entry)
        if zone is not None:
            for ring in rings(unflat(zone), ZONE_SIMPLIFY_METRES):
                areas.append({'ring': ring, 'bufferMetres': 0})
            reach = zone
        else:
            for ring in rings(unflat(shape), SIMPLIFY_METRES):
                areas.append({'ring': ring, **({} if own == buffer else {'bufferMetres': own})})
            reach = shape.buffer(own)
        for i in foreign_tree.query(reach, predicate='contains'):
            t = foreign[i]
            report['towns_inside_safety_distance'].append(
                {'town': t['name_en'] or t['name'], 'place': t['place'], 'osm': f"n{t['id']}",
                 'near': entry['label']})

    if len(areas) < 100:
        sys.exit(f'only {len(areas)} areas: not publishing')
    avoid = {'format': 'georeminder-avoid', 'version': 1, 'bufferMetres': buffer,
             'areas': areas}
    with open(f'{out_dir}/avoid.json', 'w', encoding='utf-8') as f:
        json.dump(avoid, f, separators=(',', ':'))
    with open(f'{out_dir}/avoid-report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    hows = {}
    for e in report['settlements']:
        k = e['how'].split(' ')[0]
        hows[k] = hows.get(k, 0) + 1
    print(json.dumps({'areas': len(areas), 'settlements': len(report['settlements']),
                      'left_out': len(report['left_out']), 'how': hows,
                      'towns_inside': len(report['towns_inside_safety_distance'])}))


if __name__ == '__main__':
    main(sys.argv[1:])
