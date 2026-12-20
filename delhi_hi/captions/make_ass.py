"""Build Hindi caption files (ASS for libass burn-in, SRT for players) from audio/timing.json.
Long lines are split at punctuation (or spaces) into chunks of <= MAX chars, timed in proportion to length.
Usage: python3 captions/make_ass.py --project . --w 1920 --h 1080 --out captions/hi_16x9.ass [--srt captions/hi.srt]
       [--t0 S --t1 E]  (only lines inside [t0, t1], shifted so t0 -> 0; for the reel)"""
import argparse, json, re

ap = argparse.ArgumentParser()
ap.add_argument("--project", default=".")
ap.add_argument("--w", type=int, default=1920); ap.add_argument("--h", type=int, default=1080)
ap.add_argument("--out", required=True); ap.add_argument("--srt")
ap.add_argument("--max", type=int, default=46)
ap.add_argument("--size", type=int, default=0); ap.add_argument("--margin", type=int, default=0)
ap.add_argument("--segments", default="", help="comma list of 'id:start' pairs to place lines on a new timeline (reel)")
a = ap.parse_args()

segs = json.load(open(f"{a.project}/audio/timing.json"))["segments"]
if a.segments:
    place = {int(p.split(":")[0]): float(p.split(":")[1]) for p in a.segments.split(",")}
    out = []
    for s in segs:
        if s["id"] in place:
            d = s["end"] - s["start"]; t = place[s["id"]]
            out.append(dict(s, start=t, end=t + d))
    segs = out


def split(text, n):
    if len(text) <= n:
        return [text]
    parts = re.split(r"(?<=[।,…?!])\s+", text)
    chunks, cur = [], ""
    for p in parts:
        if cur and len(cur) + 1 + len(p) > n:
            chunks.append(cur); cur = p
        else:
            cur = (cur + " " + p).strip()
    chunks.append(cur)
    res = []
    for c in chunks:                       # still too long: split at the space nearest the middle
        while len(c) > n * 1.35:
            mid = len(c) // 2; i = c.rfind(" ", 0, mid + 8)
            i = i if i > 0 else c.find(" ", mid)
            if i <= 0: break
            res.append(c[:i]); c = c[i + 1:]
        res.append(c)
    return res


cues = []
for s in segs:
    ch = split(s["caption"].strip(), a.max)
    tot = sum(len(c) for c in ch); t = s["start"]; dur = s["end"] - s["start"]
    for c in ch:
        d = dur * len(c) / tot
        cues.append([t, t + d, c]); t += d
for i in range(len(cues) - 1):            # hold briefly into short pauses, never overlap
    cues[i][1] = min(cues[i + 1][0] - 0.02, cues[i][1] + 0.35)
cues[-1][1] += 0.5


def ts(t, sep="."):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h}:{m:02d}:{s:05.2f}" if sep == "." else f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


size = a.size or round(a.h * 0.05 if a.w > a.h else a.w * 0.06)
margin = a.margin or round(a.h * 0.06)
hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {a.w}
PlayResY: {a.h}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hi,Noto Sans Devanagari,{size},&H00F2FAFF,&H000000FF,&H00101418,&H96000000,-1,0,0,0,100,100,0,0,1,{max(2, size // 14)},{max(1, size // 22)},2,{round(a.w * 0.08)},{round(a.w * 0.08)},{margin},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(a.out, "w") as f:
    f.write(hdr)
    for t0, t1, c in cues:
        f.write(f"Dialogue: 0,{ts(t0)},{ts(t1)},Hi,,0,0,0,,{c}\n")
if a.srt:
    with open(a.srt, "w") as f:
        for i, (t0, t1, c) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(t0, ',')} --> {ts(t1, ',')}\n{c}\n\n")
print(a.out, len(cues), "cues, font", size)
