#!/usr/bin/env python3
"""Builds Kohikaba's coffee-place data files from OpenStreetMap (ODbL) for fast loading in the app.

Run weekly by .github/workflows/kohikaba-data.yml. One Overpass query per US state (polite: one at a
time, pauses, clear User-Agent), then the places are cut into 0.5-degree tiles:

  v1/index.json            when it was built, which tiles exist, which areas are covered
  v1/t/<lat>_<lon>.json    {"elements":[...]}  same shape as an Overpass answer

They live on the separate "kohikaba-data" branch (one commit, replaced weekly) and phones download them
from https://cdn.jsdelivr.net/gh/cybergorisrepo-cmyk/koolhippo-site@kohikaba-data/v1/ , a free CDN for
public GitHub repos. Nothing here touches the website or its Netlify deploys.

Each element is on its own line, sorted by id, so weekly git diffs stay tiny. Only the tags the app
uses are kept. A state that still fails after retries keeps last week's places for that state (by its saved area box).
Standard library only.
"""
import hashlib, json, math, os, shutil, sys, time, urllib.parse, urllib.request

# Output folder: the workflow passes the checkout of the "kohikaba-data" branch (served by the jsDelivr CDN,
# so phones never use the website's Netlify credits). Default for local runs: ./kohikaba-data/v1
OUT = os.environ.get("KOHIKABA_DATA_OUT", os.path.join(os.path.dirname(__file__), "..", "kohikaba-data", "v1"))
SERVERS = ["https://overpass-api.de/api/interpreter", "https://overpass.private.coffee/api/interpreter",
           "https://overpass.kumi.systems/api/interpreter"]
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

def fetch(code, tries=4):
    last = None
    for attempt in range(tries):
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

def previous():
    """Last published index and places, used only for states that fail this week."""
    try:
        with open(os.path.join(OUT, "index.json"), encoding="utf-8") as f:
            idx = json.load(f)
        old = []
        for name in idx.get("tiles", []):
            with open(os.path.join(OUT, "t", name + ".json"), encoding="utf-8") as f:
                old += json.load(f)["elements"]
        return idx.get("states", {}), old
    except Exception:
        return {}, []

def add(places, states, code, els):
    if not els:
        return
    lats = [e["lat"] for e in els]; lons = [e["lon"] for e in els]
    states[code] = [round(min(lats) - 0.05, 2), round(min(lons) - 0.05, 2), round(max(lats) + 0.05, 2), round(max(lons) + 0.05, 2)]
    for e in els:
        places[f'{e["type"]}/{e["id"]}'] = e

def main():
    places, states, failed = {}, {}, []
    for code in STATES:
        try:
            els = [s for s in (slim(e) for e in fetch(code)) if s]
            print(f"{code}: {len(els)} places")
            add(places, states, code, els)
        except Exception as e:
            print(f"{code}: will retry later ({e})", file=sys.stderr)
            failed.append(code)
        time.sleep(5)
    for round_ in range(2):  # busy servers often recover after a few minutes
        if not failed:
            break
        time.sleep(180)
        still = []
        for code in failed:
            try:
                els = [s for s in (slim(e) for e in fetch(code, tries=3)) if s]
                print(f"{code}: {len(els)} places (retry)")
                add(places, states, code, els)
            except Exception as e:
                print(f"{code}: retry failed ({e})", file=sys.stderr)
                still.append(code)
            time.sleep(10)
        failed = still
    if failed:
        old_states, old = previous()
        for code in failed:
            box = old_states.get(code)
            if not box:
                print(f"{code}: no data this week and none saved", file=sys.stderr)
                continue
            keep = [e for e in old if box[0] <= e["lat"] <= box[2] and box[1] <= e["lon"] <= box[3]]
            for e in keep:
                places.setdefault(f'{e["type"]}/{e["id"]}', e)
            states[code] = box
            print(f"{code}: kept {len(keep)} places from last week")
    coverage = [states[c] for c in STATES if c in states]
    if len(places) < 10000:
        raise SystemExit(f"Only {len(places)} places: something is wrong, keeping last week's files")

    tiles = {}
    for key in sorted(places):
        e = places[key]
        tiles.setdefault(tile_of(e["lat"], e["lon"]), []).append(e)

    tmp = OUT + ".new"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(os.path.join(tmp, "t"))
    sha = {}
    for name, els in tiles.items():
        text = '{"elements":[\n' + ",\n".join(
            json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")) for e in els) + '\n]}\n'
        data = text.encode("utf-8")
        sha[name] = hashlib.sha256(data).hexdigest()  # the app rejects any tile whose bytes don't match
        with open(os.path.join(tmp, "t", name + ".json"), "wb") as f:
            f.write(data)
    index = {"v": 1, "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tile": TILE,
             "count": len(places), "tiles": sorted(tiles), "coverage": coverage, "states": states, "sha256": sha,
             "license": "Data (c) OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright"}
    with open(os.path.join(tmp, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, separators=(",", ":"))
        f.write("\n")
    shutil.rmtree(OUT, ignore_errors=True)
    os.replace(tmp, OUT)
    print(f"Wrote {len(places)} places in {len(tiles)} tiles")

if __name__ == "__main__":
    main()
