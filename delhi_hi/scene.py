import os
"""DELHI: AATH BAAR BASI. The Hindi documentary, about 4:10.

One wall: a map of India and its neighbours in the middle, the story's clusters in two rows,
the top row left to right (cold open to the Tughlaqs), the bottom row right to left (Timur to today).
A chalk tally on the Arabian Sea counts the eight cities as they are founded.
On-screen type stays in English (the engine's text shaper does not join Devanagari); the Hindi
lives in the narration and in the burned-in captions.

Every time comes from the narration: L(i) line start, E(i) line end, W(i, word) when a word lands.
"""
from engine import (HILITE, RUST, MUSTARD, WHITE, BigText, Chalk, Counter, Film, GeoMap, PenMark, Print,
                    Route, Stamp, XMarker)

K = 24000
TOP, BOT = -14000, 14000
DARK = (30, 26, 22)
CREAM = (244, 238, 226)
RED = (176, 24, 20)
LBL = dict(size=3.0, label_size=170)


def build_film(doc):
    L, E = doc.L, doc.E

    def M(i, f):                      # a fraction of the way through line i
        return L(i) + f * (E(i) - L(i))

    def W(i, word, f=0.5, nth=0, late=False):
        """When a spoken word lands (falls back to a fraction of the line). Capped at 0.6 s into the line, so
        a hero is on the board when the camera lands on it; late=True keeps the true word time."""
        try:
            t = doc.W(i, word, nth=nth)
        except ValueError:
            t = M(i, f)
        return t if late else min(t, L(i) + 0.6)

    film = Film(doc.duration, fps=30, look="wall")
    add, shot, cue = film.add, film.shot, film.cue
    _rz = float(os.environ.get("REEL_ZOOM", "0") or 0)        # 9:16 reel: push the camera in
    if _rz:
        _cam = film.cam
        film.cam = lambda t, x, y, zoom, rot=0.0: _cam(t, x, y, zoom * _rz, rot)

    def label(text, x, y, size, t, **kw):
        kw.setdefault("bar", HILITE); kw.setdefault("bar_h", 0.92); kw.setdefault("rgb", DARK); kw.setdefault("shadow", False)
        return add(BigText(text, x, y, size, t, **kw))

    def city(text, x, y, t, size=420):
        return add(BigText(text, x, y, size, t, bar=RED, bar_h=0.92, rgb=CREAM, shadow=False, hit=0.6))

    def wide(t, x, y, z, rot=0.0):    # a wide shot with a soft spotlight
        shot(t, x, y, z, rot, radius=2600 / z, strength=0.2)

    def photo(key, x, y, w, rot=0.0, t_in=0.0, label=None, label_t=None, **kw):
        """A print when the photo is on disk; until it is, a typeset card with its caption in its place."""
        m = doc.meta.get(key)
        if m and not m.get("placeholder"):
            return add(Print(key, x, y, w, rot=rot, t_in=t_in, label=label, label_t=label_t, **kw))
        text = label or ""
        return add(BigText(text, x, y + 120, max(200, min(420, 2.1 * w / max(6, len(text)))), t_in,
                           bar=RED, bar_h=0.92, rgb=CREAM, shadow=False, hit=None))

    india = add(GeoMap(doc.map("india"), K, look="explainer"))
    P = {n: india.place(n) for n in ("Delhi", "Daulatabad", "Samarkand", "Isfahan", "Rangoon", "Calcutta", "Lahore")}
    dx, dy = P["Delhi"]
    add(XMarker(dx, dy, "DELHI", t_in=M(6, 0.35), side="right", **LBL))

    # the tally of cities, chalked on the sea
    TX, TY = -4600, 4800
    city_t = [W(12, "लाल"), W(22, "सीरी", 0.9), W(23, "तुग़लक़ाबाद", 0.9), W(27, "जहाँपनाह", 0.9),
              W(29, "फ़िरोज़ाबाद", 0.5), W(33, "दीनपनाह"), W(38, "शाहजहानाबाद", 0.2), W(54, "आठवाँ", 0.8)]
    add(BigText("THE CITIES OF DELHI", TX + 1000, TY - 1300, 330, city_t[0], rgb=CREAM, hit=None))
    add(Chalk(TX - 600, TY, city_t, height=900, gap=330, rgb=(236, 230, 220), width=46, strike_t=W(63, "चले", 0.6, late=True)))

    # ===================================================== 1 COLD OPEN (1-5)
    cx, cy = -20000, TOP
    label("14 AUGUST 1947", cx, cy - 2500, 480, L(1) - 0.1, type_on=0.6, t_out=E(3))
    add(BigText("MIDNIGHT", cx, cy - 1850, 300, W(1, "आधी"), rgb=CREAM, t_out=E(3)))
    photo("P01", cx, cy + 500, 3000, rot=-1.2, t_in=L(2) + 0.05, label="NEHRU · 'TRYST WITH DESTINY'", label_t=M(2, 0.6))
    add(Counter(cx + 3600, cy + 500, 1000, 8, W(4, "आठ") - 0.1, dur=0.9, caption="CITIES"))
    title_t = E(5) + 0.25
    add(BigText("DELHI", cx + 1500, cy - 2300, 1300, title_t, rgb=CREAM, hit=None))
    add(PenMark("underline", cx + 1500, cy - 2050, 4200, 0, t_in=title_t + 0.35, dur=0.6, width=40, seed=4, rgb=(236, 230, 220)))
    cue("boom", title_t, 0.55)

    shot(0.0, cx, cy - 2600, 1.0, -0.8)
    shot(E(1) - 0.2, cx, cy - 2200, 0.9, -0.4)
    shot(L(2) + 0.5, cx, cy + 500, 0.82, -0.6)
    shot(E(2), cx, cy + 450, 0.88, -0.3)
    wide(L(3) + 0.6, cx + 1600, cy - 200, 0.42, 0.0)
    wide(E(3), cx + 1800, cy - 100, 0.38, 0.2)
    shot(W(4, "आठ") + 0.25, cx + 3600, cy + 300, 0.85, 0.5)
    shot(E(4) + 0.1, cx + 3500, cy + 200, 0.8, 0.3)
    wide(L(5) + 0.3, cx + 1600, cy - 400, 0.42, 0.0)
    shot(title_t + 0.4, cx + 1500, cy - 2700, 0.62, -0.2)
    shot(title_t + 1.2, cx + 1500, cy - 2800, 0.58, -0.3)

    # ===================================================== 2 INDRAPRASTHA (6-11)
    wide(L(6) + 0.6, dx, dy + 800, 0.22, 0.0)                    # the map: where it all is
    wide(E(6), dx, dy, 0.3, 0.0)
    cx, cy = -10000, TOP
    label("INDRAPRASTHA", cx, cy - 2600, 520, W(7, "इन्द्रप्रस्थ", 0.75) - 0.15, type_on=0.5)
    add(BigText("ON THE YAMUNA", cx, cy - 1950, 260, W(7, "यमुना"), rgb=CREAM))
    photo("P02", cx - 600, cy + 300, 3000, rot=1.0, t_in=L(8) + 0.1, label="PURANA QILA", label_t=W(8, "पुराना"))
    add(Counter(cx - 600, cy + 3100, 650, 2500, W(9, "ढाई") - 0.1, dur=1.0, suffix="+", caption="YEARS: POTTERY FROM THE DIG"))
    label("ASHOKA'S EDICT", cx + 3500, cy - 1700, 330, W(10, "अशोक"), bar=MUSTARD)
    add(BigText("FOUND IN DELHI, 1966", cx + 3500, cy - 1250, 200, W(10, "ज़मीन", 0.8), rgb=CREAM))
    photo("P03", cx + 3500, cy + 1000, 1600, rot=-1.5, t_in=L(11) + 0.1, label="IRON PILLAR · 1,600 YEARS", label_t=W(11, "सोलह"))

    shot(L(7) + 0.7, cx, cy - 2300, 0.75, 0.4)
    shot(E(7), cx, cy - 2200, 0.72, 0.2)
    shot(L(8) + 0.5, cx - 600, cy + 300, 0.85, -0.4)
    shot(E(8), cx - 600, cy + 400, 0.8, -0.2)
    shot(W(9, "ढाई") + 0.3, cx - 600, cy + 2600, 0.78, 0.0)
    shot(E(9), cx - 400, cy + 2500, 0.74, 0.2)
    shot(W(10, "अशोक") + 0.3, cx + 3500, cy - 1500, 0.85, 0.4)
    shot(E(10), cx + 3500, cy - 1300, 0.8, 0.3)
    shot(L(11) + 0.5, cx + 3500, cy + 1000, 0.75, -0.3)
    shot(E(11) + 0.2, cx + 3400, cy + 900, 0.7, -0.4)

    # ===================================================== 3 LAL KOT (12-16)
    cx, cy = 0, TOP
    city("CITY 1 · LAL KOT", cx - 600, cy - 2700, W(12, "लाल") - 0.1)
    photo("P04", cx - 600, cy - 300, 3000, rot=-1.0, t_in=L(12) + 0.2)
    photo("P24", cx - 600, cy + 2700, 4400, rot=0.6, t_in=L(13) + 0.1, label="MEHRAULI, FROM THE LAL KOT WALLS", label_t=M(13, 0.5))
    label("QILA RAI PITHORA", cx + 3700, cy - 1400, 340, W(14, "पिथौरा", 0.8) - 0.3)
    add(BigText("PRITHVIRAJ CHAUHAN", cx + 3700, cy - 900, 220, W(14, "पृथ्वीराज", 0.2), rgb=CREAM))
    add(Stamp("TARAIN 1192", cx + 3700, cy + 400, size=300, rot=-8, t_in=W(15, "बानवे", 0.3)))

    shot(L(12) + 0.6, cx - 600, cy - 1500, 0.62, 0.3)
    shot(E(12), cx - 600, cy - 1000, 0.66, 0.1)
    shot(L(13) + 0.6, cx - 600, cy + 2500, 0.62, -0.2)
    shot(E(13), cx - 500, cy + 2400, 0.6, 0.0)
    shot(W(14, "पृथ्वीराज", 0.2) + 0.3, cx + 3700, cy - 1100, 0.85, 0.4)
    shot(E(14), cx + 3700, cy - 1000, 0.8, 0.3)
    shot(W(15, "बानवे", 0.3) + 0.2, cx + 3700, cy + 200, 0.82, -0.2)
    wide(L(16) + 0.3, cx + 1600, cy, 0.4, 0.0)
    wide(E(16), cx + 2600, cy, 0.36, 0.0)

    # ===================================================== 4 QUTB (17-21)
    cx, cy = 10000, TOP
    label("DELHI SULTANATE", cx, cy - 3000, 460, L(17) + 0.3)
    add(BigText("1206", cx, cy - 2150, 640, W(17, "छह", 0.3), rgb=CREAM, hit=0.5))
    photo("P05", cx - 1300, cy + 1300, 2100, rot=-1.4, t_in=W(18, "मीनार", 0.7) - 0.3, label="QUTB MINAR", label_t=W(19, "क़ुतुब", 0.7))
    add(Counter(cx + 2300, cy + 400, 820, 73, W(20, "तिहत्तर", 0.2) - 0.1, dur=0.9, suffix=" M", caption="TALLEST BRICK MINARET"))
    add(Stamp("MONGOLS", cx + 2300, cy + 2400, size=380, rot=7, t_in=W(21, "मंगोल", 0.9)))

    shot(L(17) + 0.5, cx, cy - 2500, 0.62, 0.0)
    shot(E(17), cx, cy - 2400, 0.6, 0.2)
    shot(W(18, "मीनार", 0.7) + 0.1, cx - 1300, cy + 1100, 0.55, -0.4)
    shot(E(19), cx - 1300, cy + 1300, 0.6, -0.2)
    shot(W(20, "तिहत्तर", 0.2) + 0.3, cx + 2300, cy + 300, 0.8, 0.3)
    shot(E(20), cx + 2300, cy + 400, 0.76, 0.2)
    shot(W(21, "मंगोल", 0.9) + 0.2, cx + 2300, cy + 2200, 0.8, -0.3)
    shot(E(21) + 0.3, cx + 2300, cy + 2200, 0.76, -0.4)

    # ===================================================== 5 SIRI TO FIROZABAD (22-29)
    cx, cy = 21000, TOP
    photo("P06", cx - 1800, cy - 1700, 2600, rot=1.2, t_in=L(22) + 0.2, label="CITY 2 · SIRI", label_t=W(22, "सीरी", 0.9))
    photo("P07", cx + 1700, cy - 1700, 2600, rot=-1.0, t_in=W(23, "विशाल", 0.6) - 0.2, label="CITY 3 · TUGHLAQABAD", label_t=W(23, "तुग़लक़ाबाद", 0.9))
    photo("P08", cx - 1800, cy + 1700, 2400, rot=-0.8, t_in=L(24) + 0.2, label="NIZAMUDDIN AULIYA", label_t=W(24, "निज़ामुद्दीन"))
    label("\"HANUZ DILLI DUR AST\"", cx + 1900, cy + 1100, 300, W(25, "हनूज़", 0.4) - 0.1, type_on=0.6)
    add(BigText("DELHI IS STILL FAR AWAY", cx + 1900, cy + 1550, 200, W(25, "यानी", 0.75), rgb=CREAM))
    add(Stamp("DIED 1325", cx + 1700, cy - 1500, size=300, rot=-9, t_in=W(26, "मारा", 0.85)))
    city("CITY 4 · JAHANPANAH", cx + 1900, cy + 2800, W(27, "जहाँपनाह", 0.9) - 0.25, size=360)

    shot(L(22) + 0.6, cx - 1800, cy - 1700, 0.78, 0.4)
    shot(E(22), cx - 1700, cy - 1600, 0.75, 0.2)
    shot(W(23, "विशाल", 0.6) + 0.1, cx + 1700, cy - 1700, 0.78, -0.3)
    shot(E(23), cx + 1700, cy - 1600, 0.74, -0.4)
    shot(L(24) + 0.5, cx - 1800, cy + 1700, 0.8, 0.2)
    shot(E(24), cx - 1600, cy + 1600, 0.76, 0.1)
    shot(W(25, "हनूज़", 0.4) + 0.3, cx + 1900, cy + 1200, 0.85, -0.2)
    shot(E(25), cx + 1900, cy + 1300, 0.82, 0.0)
    shot(W(26, "मारा", 0.85) + 0.1, cx + 1700, cy - 1500, 0.8, 0.3)
    shot(L(27) + 0.4, cx + 1200, cy + 2000, 0.6, 0.0)
    shot(E(27), cx + 1800, cy + 2600, 0.68, 0.2)

    # 28: the capital marches to Daulatabad, on the map
    qx, qy = P["Daulatabad"]
    add(Route((dx, dy), (qx, qy), t_in=L(28) + 0.5, dur=1.8, bend=0.2, width=60))
    add(XMarker(qx, qy, "DAULATABAD", t_in=W(28, "दौलताबाद", 0.85), side="left", **LBL))
    photo("P09", qx - 4600, qy - 400, 2400, rot=1.5, t_in=W(28, "दौलताबाद", 0.85) + 0.1)
    add(BigText("~1,000 KM", (dx + qx) / 2 + 1700, (dy + qy) / 2 + 200, 420, W(28, "हज़ार", 0.5), rgb=CREAM))
    wide(L(28) + 0.7, (dx + qx) / 2, (dy + qy) / 2, 0.3, 0.0)
    wide(E(28) - 0.3, (dx + qx) / 2 - 1500, (dy + qy) / 2 + 300, 0.28, 0.0)

    # 29: Firozabad and its pillar, back on the top row
    photo("P10", cx + 5400, cy - 200, 1800, rot=1.8, t_in=L(29) + 0.4, label="CITY 5 · FIROZABAD", label_t=W(29, "फ़िरोज़ाबाद", 0.5))
    add(PenMark("arrow", cx + 5400, cy + 1900, 0, -600, t_in=W(29, "स्तंभ", 0.75), dur=0.4, width=34, seed=9, rgb=(236, 230, 220)))
    add(BigText("ASHOKA'S PILLAR", cx + 5400, cy + 2700, 240, W(29, "स्तंभ", 0.75), rgb=CREAM))
    shot(L(29) + 1.0, cx + 5400, cy, 0.66, 0.3)
    shot(W(29, "स्तंभ", 0.75) + 0.2, cx + 5400, cy + 900, 0.62, 0.4)
    shot(E(29) + 0.4, cx + 5300, cy + 900, 0.58, 0.2)

    # ===================================================== 6 TIMUR TO HUMAYUN (30-36), bottom row, right to left
    sx, sy = P["Samarkand"]
    add(XMarker(sx, sy, "SAMARKAND", t_in=W(30, "समरकंद"), side="left", **LBL))
    add(Route((sx, sy), (dx, dy), t_in=W(30, "समरकंद") + 0.2, dur=1.5, bend=-0.15, width=60))
    photo("P11", sx - 1600, sy + 2600, 1600, rot=-1.5, t_in=W(30, "तैमूर") - 0.2, label="TIMUR · 1398", label_t=W(30, "तैमूर"))
    add(Stamp("SACKED", dx + 900, dy + 900, size=420, rot=-6, t_in=W(31, "लूट", 0.8)))
    wide(L(30) + 0.6, (sx + dx) / 2, (sy + dy) / 2 + 1000, 0.26, 0.0)
    wide(E(30), (sx + dx) / 2, (sy + dy) / 2 + 1000, 0.25, 0.0)
    shot(W(31, "लूट", 0.8) + 0.2, dx + 700, dy + 600, 0.55, -0.3)
    shot(E(31) + 0.2, dx + 700, dy + 700, 0.5, -0.2)

    cx, cy = 25000, BOT
    photo("P12", cx - 2000, cy - 400, 1800, rot=-1.3, t_in=W(32, "बाबर") - 0.2, label="EMPEROR BABUR", label_t=W(32, "बाबर"))
    label("PANIPAT · 1526", cx - 2000, cy - 2900, 380, W(32, "पंद्रह", 0.1))
    city("CITY 6 · DINPANAH", cx + 1600, cy - 2900, W(33, "दीनपनाह", 0.6) - 0.15, size=360)
    photo("P02", cx + 1600, cy - 700, 2500, rot=1.4, t_in=W(34, "शेरशाह", 0.2) - 0.1, label="SHER SHAH SURI'S FORT", label_t=W(34, "क़िला", 0.9))
    add(BigText("HUMAYUN · 1556", cx + 1600, cy + 1700, 300, W(35, "गिरकर", 0.6), rgb=CREAM))
    photo("P13", cx + 4900, cy + 200, 2300, rot=-1.0, t_in=W(36, "मक़बरा", 0.4) - 0.2, label="HUMAYUN'S TOMB", label_t=W(36, "मक़बरा", 0.4))
    add(BigText("THE TAJ BEFORE THE TAJ", cx + 4900, cy + 2600, 220, W(36, "ताज", 0.7), rgb=CREAM))

    shot(L(32) + 0.6, cx - 2000, cy - 1700, 0.55, 0.2)
    shot(W(32, "बाबर") + 0.3, cx - 2000, cy - 250, 0.58, -0.3)
    shot(E(32) - 0.2, cx - 1950, cy - 250, 0.56, -0.2)
    shot(L(33) + 0.4, cx + 1600, cy - 2600, 0.8, 0.3)
    shot(L(34) + 0.4, cx + 1600, cy - 900, 0.72, 0.4)
    shot(E(34), cx + 1600, cy - 800, 0.7, 0.2)
    shot(W(35, "गिरकर", 0.6) + 0.2, cx + 1600, cy + 1300, 0.85, -0.2)
    shot(L(36) + 0.6, cx + 4900, cy + 300, 0.65, -0.3)
    shot(E(36) + 0.2, cx + 4900, cy + 600, 0.6, -0.2)

    # ===================================================== 7 SHAHJAHANABAD (37-42)
    cx, cy = 14000, BOT
    city("CITY 7 · 1639", cx, cy - 3000, W(37, "सोलह", 0.05), size=460)
    add(BigText("SHAHJAHANABAD", cx, cy - 2200, 380, W(38, "शाहजहानाबाद", 0.2) - 0.1, rgb=CREAM, hit=0.4))
    add(BigText("TODAY: OLD DELHI", cx, cy - 1750, 220, W(38, "पुरानी", 0.7), rgb=CREAM))
    photo("P14", cx - 2600, cy + 600, 2700, rot=-1.2, t_in=E(38) - 0.2, label="RED FORT · 1858", label_t=W(39, "लाल", 0.8, nth=1))
    photo("P15", cx + 600, cy + 700, 2500, rot=0.9, t_in=L(40) + 0.1, label="CHANDNI CHOWK · 1858", label_t=W(40, "चाँदनी"))
    photo("P16", cx + 3800, cy + 600, 2600, rot=-0.7, t_in=W(41, "जामा", 0.8) - 0.3, label="JAMA MASJID", label_t=W(41, "जामा", 0.8))

    shot(L(37) + 0.6, cx, cy - 2700, 0.62, 0.0)
    shot(E(37), cx, cy - 2500, 0.6, 0.2)
    shot(L(38) + 0.4, cx, cy - 2100, 0.72, 0.3)
    shot(E(38) - 0.1, cx - 300, cy - 1950, 0.74, 0.3)
    shot(L(39) + 0.5, cx - 2600, cy + 600, 0.8, -0.3)
    shot(E(39), cx - 2500, cy + 700, 0.77, -0.2)
    shot(L(40) + 0.5, cx + 600, cy + 700, 0.82, 0.3)
    shot(E(40), cx + 700, cy + 700, 0.78, 0.2)
    shot(W(41, "जामा", 0.8) + 0.1, cx + 3800, cy + 600, 0.78, -0.2)
    wide(L(42) + 0.3, cx + 600, cy, 0.38, 0.0)
    wide(E(42) + 0.3, cx + 600, cy, 0.34, 0.0)

    # ===================================================== 8 NADIR SHAH TO 1857 (43-48)
    ix, iy = P["Isfahan"]
    add(Route((ix, iy), (dx, dy), t_in=L(43) + 0.4, dur=1.4, bend=-0.12, width=60))
    photo("P17", ix - 1300, iy + 2300, 1700, rot=1.3, t_in=W(43, "नादिर") - 0.2, label="NADIR SHAH · 1739", label_t=W(43, "नादिर"))
    label("PEACOCK THRONE", ix + 2300, iy + 3600, 280, W(44, "तख़्त", 0.4))
    label("KOH-I-NOOR", ix + 2300, iy + 4200, 280, W(44, "कोहिनूर", 0.85), bar=MUSTARD)
    wide(L(43) + 0.6, (ix + dx) / 2, iy + 1200, 0.3, 0.0)
    shot(W(43, "नादिर") + 0.3, ix - 500, iy + 2600, 0.5, 0.3)
    shot(W(44, "कोहिनूर", 0.85) + 0.2, ix + 1200, iy + 3300, 0.55, 0.1)

    cx, cy = 4000, BOT
    add(BigText("1857", cx - 1700, cy - 2700, 760, W(45, "सत्तावन", 0.1), rgb=CREAM, hit=0.6))
    photo("P18", cx - 1700, cy - 100, 1900, rot=-1.0, t_in=W(45, "बहादुर", 0.6) - 0.2, label="BAHADUR SHAH ZAFAR", label_t=W(45, "ज़फ़र", 0.75))
    add(Stamp("RETAKEN", cx - 1700, cy + 200, size=380, rot=8, t_in=W(46, "छीन", 0.8)))
    shot(L(45) + 0.5, cx - 1700, cy - 2300, 0.7, -0.2)
    shot(W(45, "बहादुर", 0.6) + 0.2, cx - 1700, cy - 200, 0.72, 0.2)
    shot(W(46, "छीन", 0.8) + 0.2, cx - 1700, cy, 0.78, 0.3)

    rx, ry = P["Rangoon"]
    add(Route((dx, dy), (rx, ry), t_in=L(47) + 0.4, dur=1.4, bend=0.15, width=60))
    add(XMarker(rx, ry, "RANGOON", t_in=W(47, "रंगून", 0.4), side="left", **LBL))
    add(BigText("EXILED · DIED 1862", rx - 800, ry + 1600, 280, W(47, "मौत", 0.9), rgb=CREAM))
    wide(L(47) + 0.6, (dx + rx) / 2, (dy + ry) / 2, 0.28, 0.0)
    wide(E(47), (dx + rx) / 2 + 600, (dy + ry) / 2 + 500, 0.27, 0.0)

    city("THE END OF THE MUGHALS", cx + 2000, cy - 400, W(48, "ख़त्म", 0.6) - 0.2, size=330)
    shot(L(48) + 0.5, cx + 1400, cy - 400, 0.55, 0.0)
    shot(E(48) + 0.3, cx + 1600, cy - 400, 0.6, 0.2)

    # ===================================================== 9 NEW DELHI (49-54)
    cx, cy = -6000, BOT
    photo("P19", cx - 1600, cy - 600, 3100, rot=-0.8, t_in=L(49) + 0.1, label="DELHI DURBAR · 12 DECEMBER 1911", label_t=W(49, "दरबार"))
    shot(L(49) + 0.6, cx - 1600, cy - 600, 0.72, -0.2)
    shot(E(49), cx - 1500, cy - 500, 0.7, 0.0)
    kx, ky = P["Calcutta"]
    add(XMarker(kx, ky, "CALCUTTA", t_in=W(50, "कलकत्ता"), side="right", **LBL))
    add(Route((kx, ky), (dx, dy), t_in=W(50, "कलकत्ता") + 0.2, dur=1.2, bend=0.18, width=60))
    wide(L(50) + 0.6, (kx + dx) / 2, (ky + dy) / 2, 0.32, 0.0)
    wide(E(50) + 0.2, (kx + dx) / 2 - 500, (ky + dy) / 2 - 300, 0.3, 0.0)
    city("CITY 8 · NEW DELHI", cx + 2700, cy - 2900, W(51, "शहर", 0.85) - 0.3)
    add(BigText("LUTYENS & BAKER · RAISINA HILL", cx + 2700, cy - 2250, 200, W(51, "लुटियंस", 0.1), rgb=CREAM))
    photo("P20", cx + 2700, cy - 400, 2800, rot=1.0, t_in=L(52) + 0.1, label="RASHTRAPATI BHAVAN", label_t=W(52, "राष्ट्रपति"))
    photo("P21", cx + 2700, cy + 2600, 2700, rot=-1.0, t_in=W(53, "इंडिया", 0.85) - 0.3, label="INDIA GATE", label_t=W(53, "इंडिया", 0.85))
    add(BigText("1931", cx - 1600, cy + 2400, 760, W(54, "इकत्तीस", 0.2), rgb=CREAM, hit=0.5))
    shot(L(51) + 0.6, cx + 2700, cy - 2500, 0.72, 0.3)
    shot(E(51), cx + 2700, cy - 2400, 0.7, 0.2)
    shot(L(52) + 0.4, cx + 2700, cy - 400, 0.78, -0.2)
    shot(W(53, "इंडिया", 0.85), cx + 2700, cy + 2400, 0.75, 0.2)
    shot(L(54) + 0.4, cx - 1600, cy + 2200, 0.72, -0.2)
    shot(W(54, "आठवाँ", 0.8) + 0.2, TX + 400, TY - 300, 0.42, 0.0)    # the eighth chalk mark
    shot(E(54) + 0.6, TX + 400, TY - 300, 0.4, 0.0)

    # ===================================================== 10 1947 (55-59)
    cx, cy = -16000, BOT
    photo("P01", cx - 1800, cy - 1200, 2600, rot=1.0, t_in=L(55) + 0.1, label="MIDNIGHT · 15 AUGUST 1947", label_t=M(55, 0.6))
    photo("P22", cx + 1600, cy - 1100, 2600, rot=-1.2, t_in=W(56, "बँटवारा", 0.8) - 0.3, label="REFUGEES · KOTLA CAMP · 1947", label_t=E(56))
    add(Stamp("PARTITION", cx + 1600, cy - 800, size=360, rot=-7, t_in=W(56, "बँटवारा", 0.8)))
    shot(L(55) + 0.5, cx - 1800, cy - 1200, 0.78, 0.3)
    shot(L(56) + 0.4, cx + 1600, cy - 1100, 0.74, -0.3)
    shot(E(56) + 0.2, cx + 1600, cy - 1000, 0.72, -0.2)
    lx, ly = P["Lahore"]
    add(XMarker(lx, ly, "LAHORE", t_in=W(57, "पंजाब", 0.6), side="left", **LBL))
    add(Route((lx, ly), (dx, dy), t_in=W(57, "पंजाब", 0.6) + 0.1, dur=1.0, bend=0.2, width=60))
    shot(W(57, "पंजाब", 0.6) + 0.2, (lx + dx) / 2, (ly + dy) / 2, 0.5, 0.0, radius=4000, strength=0.25)
    shot(E(57), (lx + dx) / 2, (ly + dy) / 2, 0.48, 0.0, radius=4000, strength=0.25)
    for k, (name, word) in enumerate((("LAJPAT NAGAR", "लाजपत"), ("RAJINDER NAGAR", "राजेंद्र"), ("PATEL NAGAR", "पटेल"))):
        label(name, cx, cy + 1600 + k * 650, 320, W(58, word, 0.2 + 0.2 * k), bar=MUSTARD if k % 2 else HILITE)
    shot(L(58) + 0.4, cx, cy + 2200, 0.72, 0.2)
    shot(E(58), cx, cy + 2300, 0.7, 0.0)
    wide(L(59) + 0.5, cx, cy, 0.36, 0.0)
    wide(E(59) + 0.3, cx - 1500, cy, 0.34, 0.0)

    # ===================================================== 11 TODAY AND CLOSE (60-64)
    cx, cy = -26000, BOT
    photo("P23", cx, cy - 900, 3000, rot=1.0, t_in=L(60) + 0.1, label="DELHI METRO · 2002", label_t=W(60, "मेट्रो"))
    add(Counter(cx, cy + 2300, 800, 3, W(61, "तीन") - 0.1, dur=0.7, suffix=" CRORE+", caption="PEOPLE IN AND AROUND DELHI"))
    shot(L(60) + 0.5, cx, cy - 900, 0.78, -0.3)
    shot(E(60), cx, cy - 800, 0.75, -0.2)
    shot(W(61, "तीन") + 0.3, cx, cy + 2000, 0.72, 0.2)
    shot(E(61), cx, cy + 2000, 0.7, 0.3)
    shot(L(62) + 0.9, TX + 400, TY - 300, 0.42, 0.0)                    # the tally of eight cities
    shot(E(62), TX + 400, TY - 300, 0.45, 0.0)
    shot(E(63) + 0.2, TX + 400, TY - 300, 0.43, 0.0)
    add(BigText("DELHI", dx, dy - 600, 3400, W(64, "यहीं", 0.5, late=True), rgb=CREAM, hit=0.7))
    wide(W(64, "यहीं", 0.5, late=True) + 0.3, dx, dy - 1400, 0.11, 0.0)
    wide(film.duration, 0, 0, 0.062, 0.0)                               # the whole wall

    # score-like moments
    for i in (6, 12, 17, 22, 30, 37, 43, 49, 55, 60):
        cue("riser", L(i) - 1.3, 0.35, dur=1.2)
    cue("boom", W(64, "यहीं", 0.5, late=True), 0.6)
    for k in range(4):
        cue("heartbeat", L(45) + k * 1.0, 0.5)
        cue("heartbeat", L(56) + k * 1.0, 0.45)
    # beat hits on the key moments
    cue("boom", L(4) + 1.2, 0.5)                                   # "eight times"
    for i, word, g in ((30, "तैमूर", 0.5), (31, "लूट", 0.55), (43, "नादिर", 0.5), (44, "कोहिनूर", 0.45),
                       (50, "दिल्ली", 0.55), (56, "बँटवारा", 0.6), (63, "चले", 0.5)):
        try:
            cue("impact", W(i, word, 0.2, late=True), g)
        except Exception:
            cue("impact", L(i) + 0.3, g)
    cue("boom", L(49) + 0.1, 0.45)                                 # 1911
    film.room_tone = [[0, film.duration]]

    film.fade_in, film.fade_out = 0.9, 2.4
    return film
