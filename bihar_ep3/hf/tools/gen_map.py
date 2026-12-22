#!/usr/bin/env python3
"""Project Natural Earth (public domain) boundaries and rivers into one SVG fragment for the film.

  python3 gen_map.py <geo_dir> <out_json>

Writes JSON with: viewBox, India states (Bihar flagged), Nepal, rivers, and city points, all in one
projected space (equirectangular with cos(lat0) scaling), so HTML can place labels on top.
"""
import json, math, sys

GEO, OUT = sys.argv[1], sys.argv[2]
LON0, LAT1 = 68.0, 37.2         # top-left of projected space
K = 60.0                        # px per degree latitude
CL = math.cos(math.radians(25))


def P(lon, lat):
    return ((lon - LON0) * K * CL, (LAT1 - lat) * K)


def ring_d(ring, step=1):
    pts = [P(*p[:2]) for p in ring[::step]]
    return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def geom_d(g, step=1):
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return "".join(ring_d(r, step) for poly in polys for r in poly[:1])


adm1 = json.load(open(f"{GEO}/ne_10m_admin_1_states_provinces.geojson"))
states = []
for f in adm1["features"]:
    p = f["properties"]
    if p.get("admin") != "India":
        continue
    states.append({"name": p["name"], "d": geom_d(f["geometry"], 1 if p["name"] in ("Bihar", "Jharkhand") else 2)})

# Country outlines from Natural Earth's India point-of-view file, so India is drawn with its official
# boundary: all of Jammu & Kashmir and Ladakh (including the areas under Pakistani and Chinese control).
adm0 = json.load(open(f"{GEO}/ne_10m_admin_0_countries_ind.geojson"))
countries, india = {}, ""
for f in adm0["features"]:
    n = f["properties"]["ADMIN"]
    if n in ("Nepal", "China", "Pakistan", "Bangladesh", "Bhutan"):
        countries[n] = geom_d(f["geometry"], 2)
    if n == "India":
        india = geom_d(f["geometry"], 1)

riv = json.load(open(f"{GEO}/ne_10m_rivers_lake_centerlines.geojson"))
WANT = {"Ganges": "ganga", "Yamuna": "yamuna", "Ghäghara": "ghaghara", "Gandak": "gandak",
        "Son": "son", "Kosi": "kosi", "Bagmati": "bagmati", "Kosi (Saptakosi)": "kosi", "Sapt Kosi": "kosi"}
rivers = {}
for f in riv["features"]:
    n = f["properties"].get("name")
    if n not in WANT:
        continue
    g = f["geometry"]
    lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    d = rivers.get(WANT[n], "")
    for l in lines:
        pts = [P(*p[:2]) for p in l]
        d += "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    rivers[WANT[n]] = d

# Rivers missing from Natural Earth 10m: approximate courses through real towns.
FALLBACK = {
 "kosi": [(86.93, 26.85), (86.95, 26.55), (86.85, 26.25), (86.75, 25.95), (86.80, 25.70), (87.05, 25.45), (87.25, 25.35)],
 "bagmati": [(85.35, 27.30), (85.45, 26.85), (85.60, 26.50), (85.90, 26.10), (86.20, 25.75), (86.45, 25.55)],
 "gandak": [(84.05, 27.45), (84.25, 27.05), (84.60, 26.60), (84.95, 26.20), (85.10, 25.90), (85.18, 25.65)],
 "son": [(81.70, 22.70), (82.30, 23.60), (82.80, 24.20), (83.60, 24.50), (84.10, 24.70), (84.50, 25.10), (84.85, 25.55)],
}
for k, pts in FALLBACK.items():
    if k not in rivers:
        rivers[k] = "M" + "L".join("%.1f,%.1f" % P(*p) for p in pts)

CITIES = {  # lon, lat
    "Patna": (85.14, 25.61), "Gaya": (85.00, 24.79), "Bodh Gaya": (84.99, 24.70), "Rajgir": (85.42, 25.03),
    "Nalanda": (85.44, 25.14), "Vaishali": (85.13, 25.99), "Bhagalpur": (86.98, 25.24), "Vikramshila": (87.28, 25.32),
    "Muzaffarpur": (85.39, 26.12), "Darbhanga": (85.90, 26.15), "Madhubani": (86.08, 26.35), "Sitamarhi": (85.49, 26.59),
    "Sasaram": (84.03, 24.95), "Buxar": (83.98, 25.56), "Chausa": (83.90, 25.52), "Munger": (86.47, 25.37),
    "Hajipur": (85.21, 25.69), "Sonepur": (85.18, 25.70), "Jagdishpur": (84.42, 25.47), "Champaran": (84.78, 27.0),
    "Ziradei": (84.20, 26.12), "Lauriya": (84.40, 27.03), "Kathmandu": (85.32, 27.72), "Delhi": (77.21, 28.61),
    "Lucknow": (80.95, 26.85), "Varanasi": (82.97, 25.32), "Kolkata": (88.36, 22.57), "Ranchi": (85.33, 23.34),
    "Kannauj": (79.92, 27.06), "Purnia": (87.47, 25.78),
}
cities = {k: P(*v) for k, v in CITIES.items()}

json.dump({"K": K, "CL": CL, "LON0": LON0, "LAT1": LAT1, "w": round((97.6 - LON0) * K * CL), "h": round((LAT1 - 6) * K),
           "states": states, "countries": countries, "india": india, "rivers": rivers, "cities": cities},
          open(OUT, "w"), ensure_ascii=False)
print("states", len(states), "rivers", list(rivers), "bytes", sum(len(s["d"]) for s in states))
