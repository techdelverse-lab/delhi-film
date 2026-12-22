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
    states.append({"name": p["name"], "d": geom_d(f["geometry"], 1 if p["name"] in ("Rajasthan",) else 2)})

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
WANT = {"Ganges": "ganga", "Yamuna": "yamuna", "Chambal": "chambal", "Banas": "banas", "Mahi": "mahi", "Sutlej": "sutlej", "Indus": "indus", "Narmada": "narmada", "Betwa": "betwa"}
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
 "luni": [(74.55, 26.45), (73.9, 26.15), (73.3, 26.0), (72.75, 25.95), (72.24, 25.83), (71.75, 25.3), (71.3, 24.85), (71.1, 24.55)],
 "canal": [(74.95, 31.15), (74.25, 30.2), (73.75, 29.6), (73.0, 28.8), (72.3, 28.0), (71.6, 27.45), (71.1, 27.0)],
 "aravalli": [(77.2, 28.6), (76.6, 27.55), (75.8, 26.9), (74.65, 26.45), (74.0, 25.7), (73.6, 25.15), (72.9, 24.7), (72.4, 24.2)],
}
for k, pts in FALLBACK.items():
    if k not in rivers:
        rivers[k] = "M" + "L".join("%.1f,%.1f" % P(*p) for p in pts)

CITIES = {  # lon, lat
    "Jaipur": (75.79, 26.91), "Jodhpur": (73.02, 26.24), "Udaipur": (73.71, 24.59), "Jaisalmer": (70.91, 26.91),
    "Bikaner": (73.31, 28.02), "Ajmer": (74.64, 26.45), "Pushkar": (74.55, 26.49), "Chittorgarh": (74.63, 24.89),
    "Kota": (75.86, 25.18), "Mount Abu": (72.71, 24.59), "Bharatpur": (77.49, 27.22), "Ranthambore": (76.45, 26.02),
    "Kumbhalgarh": (73.58, 25.15), "Haldighati": (73.69, 24.89), "Kalibangan": (74.13, 29.47), "Bairat": (76.17, 27.45),
    "Pokhran": (71.92, 26.92), "Bhadla": (71.92, 27.53), "Makrana": (74.72, 27.04), "Amber": (75.85, 26.99),
    "Tarain": (76.93, 29.79), "Khanwa": (77.25, 27.03), "Auwa": (73.55, 25.62), "Alwar": (76.6, 27.55),
    "Delhi": (77.21, 28.61), "Agra": (78.01, 27.18), "Lahore": (74.34, 31.55), "Ahmedabad": (72.57, 23.02), "Karachi": (67.0, 24.86),
    "Ganganagar": (73.88, 29.91), "Barmer": (71.39, 25.75),
}
cities = {k: P(*v) for k, v in CITIES.items()}

json.dump({"K": K, "CL": CL, "LON0": LON0, "LAT1": LAT1, "w": round((97.6 - LON0) * K * CL), "h": round((LAT1 - 6) * K),
           "states": states, "countries": countries, "india": india, "rivers": rivers, "cities": cities},
          open(OUT, "w"), ensure_ascii=False)
print("states", len(states), "rivers", list(rivers), "bytes", sum(len(s["d"]) for s in states))
