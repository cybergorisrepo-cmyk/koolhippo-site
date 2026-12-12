#!/usr/bin/env python3
"""Builds Kohikaba's coffee-place data files from OpenStreetMap (ODbL) for fast loading in the app.

Run weekly by .github/workflows/kohikaba-data.yml. One Overpass query per US state (polite: one at a
time, pauses, clear User-Agent), then the places are cut into 0.5-degree tiles:

  data/kohikaba/v1/index.json            when it was built, which tiles exist, which areas are covered
  data/kohikaba/v1/t/<lat>_<lon>.json    {"elements":[...]}  same shape as an Overpass answer

Each element is on its own line, sorted by id, so weekly git diffs stay tiny. Only the tags the app
uses are kept. If any state fails, nothing is written and last week's files stay live.
Standard library only.
"""
import json, math, os, shutil, sys, time, urllib.parse, urllib.request

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "kohikaba", "v1")
SERVERS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
UA = "KohikabaDataBuilder/1.0 (KoolHippo LLC; https://koolhippo.com; weekly, one query at a time)"
TILE = 0.5
STATES = ("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY "
          "NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR").split()
KEEP = {"name", "brand", "brand:wikidata", "amenity", "shop", "craft", "roastery", "wholesale", "cuisine",
        "addr:housenumber", "addr:street", "addr:city", "opening_hours", "website", "contact:website",
        "phone", "contact:phone", "internet_access", "outdoor_seating", "takeaway", "wheelchair",
        "drive_through", "power_supply"}

def query(code):
    return f"""[out:json][timeout:300];
area["ISO3166-2"="US-{code}"]["admin_level"="4"]->.a;
(
  nwr["amenity"="cafe"](area.a);
  nwr["shop"="coffee"](area.a);
  nwr["craft"="coffee_roaster"](area.a);
  nwr["roastery"="yes"](area.a);
  nwr["wholesale"~"coffee"](area.a);
);
out center tags;"""

def fetch(code):
    last = None
    for attempt in range(4):
        url = SERVERS[attempt % len(SERVERS)]
        try:
            data = urllib.parse.urlencode({"data": query(code)}).encode()
            req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=360) as r:
                body = json.loads(r.read().decode("utf-8"))
            remark = str(body.get("remark", ""))
            if "error" in remark.lower() or "timed out" in remark.lower():
                raise RuntimeError(remark[:200])
            return body["elements"]
        except Exception as e:  # retry politely on any failure
            last = e
            print(f"  {code}: try {attempt + 1} failed: {e}", file=sys.stderr)
            time.sleep(30 * (attempt + 1))
    raise RuntimeError(f"{code} failed: {last}")

def slim(el):
    tags = {k: v for k, v in (el.get("tags") or {}).items() if k in KEEP or k.startswith("socket:")}
    if "name" not in tags and "brand" not in tags:
        return None
    lat = el.get("lat", (el.get("center") or {}).get("lat"))
    lon = el.get("lon", (el.get("center") or {}).get("lon"))
    if lat is None or lon is None:
        return None
    return {"type": el["type"], "id": el["id"], "lat": round(lat, 6), "lon": round(lon, 6), "tags": tags}

def tile_of(lat, lon):
    return f"{math.floor(lat / TILE) * TILE:.1f}_{math.floor(lon / TILE) * TILE:.1f}"

def main():
    places, coverage = {}, []
    for code in STATES:
        els = [s for s in (slim(e) for e in fetch(code)) if s]
        print(f"{code}: {len(els)} places")
        if els:
            lats = [e["lat"] for e in els]; lons = [e["lon"] for e in els]
            coverage.append([round(min(lats) - 0.05, 2), round(min(lons) - 0.05, 2), round(max(lats) + 0.05, 2), round(max(lons) + 0.05, 2)])
        for e in els:
            places[f'{e["type"]}/{e["id"]}'] = e
        time.sleep(5)
    if len(places) < 10000:
        raise SystemExit(f"Only {len(places)} places: something is wrong, keeping last week's files")

    tiles = {}
    for key in sorted(places):
        e = places[key]
        tiles.setdefault(tile_of(e["lat"], e["lon"]), []).append(e)

    tmp = OUT + ".new"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(os.path.join(tmp, "t"))
    for name, els in tiles.items():
        with open(os.path.join(tmp, "t", name + ".json"), "w", encoding="utf-8") as f:
            f.write('{"elements":[\n')
            f.write(",\n".join(json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")) for e in els))
            f.write('\n]}\n')
    index = {"v": 1, "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tile": TILE,
             "count": len(places), "tiles": sorted(tiles), "coverage": coverage,
             "license": "Data (c) OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright"}
    with open(os.path.join(tmp, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, separators=(",", ":"))
        f.write("\n")
    shutil.rmtree(OUT, ignore_errors=True)
    os.replace(tmp, OUT)
    print(f"Wrote {len(places)} places in {len(tiles)} tiles")

if __name__ == "__main__":
    main()
