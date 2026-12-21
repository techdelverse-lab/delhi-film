#!/usr/bin/env python3
"""Project Natural Earth (public domain) boundaries and rivers into one SVG fragment for the film.

  python3 gen_map.py <geo_dir> <out_json>

Writes JSON with: viewBox, India states (UP flagged), Nepal, rivers, and city points, all in one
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
    states.append({"name": p["name"], "d": geom_d(f["geometry"], 1 if p["name"] == "Uttar Pradesh" else 2)})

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
        "Chambal": "chambal", "Betwa": "betwa", "Son": "son"}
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

# Gomti and Saryu are not in Natural Earth 10m: approximate courses through real towns
# (Gomat Taal near Pilibhit -> Lakhimpur Kheri -> Sitapur -> Lucknow -> Sultanpur -> Jaunpur -> Ganga at Kaithi).
gomti = [(80.10, 28.63), (80.30, 28.20), (80.52, 27.80), (80.68, 27.45), (80.86, 27.05), (80.95, 26.85), (81.30, 26.60),
         (81.70, 26.45), (82.07, 26.26), (82.40, 26.00), (82.69, 25.75), (82.95, 25.60), (83.13, 25.49)]
rivers["gomti"] = "M" + "L".join("%.1f,%.1f" % P(*p) for p in gomti)

CITIES = {  # lon, lat
    "Delhi": (77.21, 28.61), "Lucknow": (80.95, 26.85), "Kanpur": (80.33, 26.45), "Varanasi": (82.97, 25.32),
    "Prayagraj": (81.85, 25.44), "Agra": (78.01, 27.18), "Ayodhya": (82.20, 26.80), "Mathura": (77.67, 27.49),
    "Kannauj": (79.92, 27.06), "Jaunpur": (82.69, 25.75), "Meerut": (77.71, 28.98), "Jhansi": (78.57, 25.45),
    "Gorakhpur": (83.37, 26.76), "Bareilly": (79.43, 28.37), "Aligarh": (78.08, 27.88), "Moradabad": (78.77, 28.84),
    "Firozabad": (78.39, 27.15), "Noida": (77.39, 28.54), "Saharanpur": (77.55, 29.96), "Ballia": (84.15, 25.76),
    "Faizabad": (82.14, 26.78), "Bhadohi": (82.57, 25.40), "Malihabad": (80.71, 26.92), "Chauri Chaura": (83.58, 26.64),
    "Kakori": (80.80, 26.87), "Fatehpur Sikri": (77.66, 27.09), "Panipat": (76.97, 29.39), "Ghazni": (68.42, 33.55),
    "Kathmandu": (85.32, 27.72),
}
cities = {k: P(*v) for k, v in CITIES.items()}

json.dump({"K": K, "CL": CL, "LON0": LON0, "LAT1": LAT1, "w": round((97.6 - LON0) * K * CL), "h": round((LAT1 - 6) * K),
           "states": states, "countries": countries, "india": india, "rivers": rivers, "cities": cities},
          open(OUT, "w"), ensure_ascii=False)
print("states", len(states), "rivers", list(rivers), "bytes", sum(len(s["d"]) for s in states))
