#!/usr/bin/env python3
"""Build a 9:16 short from the finished EP2 film.

  python3 make_short.py cities|history <film.mp4> <out.mp4>

Layout (1080x1920): blurred film behind; the film's picture above its burned captions
(1920x890 → 1080x500) in the middle; title on top; big captions below; credit line at the foot.
"""
import json, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent.parent
SEG = {str(s["id"]): s for s in json.load(open(HERE / "audio/timing.json"))["segments"]}
SCORE = HERE.parent / "delhi_hi/audio/score.mp3"

SHORTS = {
    "cities": dict(kick="EP 2 · UTTAR PRADESH", title="UP के शहर<br><span>और उनकी पहचान</span>",
                   parts=[(SEG["77"]["start"] - .11, SEG["93"]["end"] + .32)], lines=[str(i) for i in range(77, 94)], audio="mix"),
    "history": dict(kick="EP 2 · UTTAR PRADESH", title="UP के 1000 साल<br><span>60 सेकंड में</span>",
                    lines=["21", "23", "26", "35", "43", "48", "56", "61", "63", "71", "72", "76", "97", "98"], audio="voice"),
}

PAGE = """<!doctype html><html><head><meta charset=utf-8><style>
@font-face{font-family:Cond;src:url(file://%s/hf/assets/fonts/cond.ttf)}
html,body{margin:0;background:transparent;width:1080px}
.k{font:400 44px Cond;letter-spacing:.3em;color:#ffb547;text-align:center}
.t{font:800 96px/1.15 "Noto Sans","Noto Sans Devanagari";color:#fff;text-align:center;text-shadow:0 6px 30px #000}
.t span{font-size:64px;color:#ffd27a}
.c{display:flex;align-items:center;justify-content:center;height:330px;padding:0 60px}
.c div{font:700 60px/1.4 "Noto Sans","Noto Sans Devanagari";color:#fff;text-align:center;background:rgba(0,0,0,.55);padding:14px 30px;border-radius:18px;text-shadow:0 2px 8px #000}
.f{font:500 26px "Noto Sans";color:#fffa;text-align:center;line-height:1.5}
.f b{color:#ffb547;font-size:40px;font:400 46px Cond;letter-spacing:.12em}
</style></head><body>%s</body></html>"""


def pngs(items, d):
    """items: {name: (html, height)} → transparent PNGs rendered by Chromium."""
    js = d / "r.js"
    jobs = [{"name": str(d / f"{k}.png"), "html": PAGE % (HERE, v[0]), "h": v[1]} for k, v in items.items()]
    (d / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False))
    js.write_text("""const {chromium}=require('playwright');const jobs=require(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});
for(const j of jobs){await p.setViewportSize({width:1080,height:j.h});await p.setContent(j.html);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:j.name,omitBackground:true});}await b.close();})();""")
    subprocess.run(["node", str(js), str(d / "jobs.json")], check=True)


def main(kind, film, out):
    S = SHORTS[kind]
    with tempfile.TemporaryDirectory() as td:
        d = pathlib.Path(td)
        # parts of the film and where each caption lands in the short
        if "parts" in S:
            parts = S["parts"]
        else:
            parts = [(SEG[i]["start"] - .12, SEG[i]["end"] + .3) for i in S["lines"]]
        caps, off = [], 0.0
        for a, b in parts:
            for i in S["lines"]:
                s = SEG[i]
                if s["start"] >= a - .2 and s["end"] <= b + .5:
                    caps.append((i, max(0, s["start"] - a) + off, min(b, s["end"] + .3) - a + off))
            off += b - a
        T = off
        items = {"title": (f'<div class=k>{S["kick"]}</div><div class=t>{S["title"]}</div>', 380),
                 "foot": ('<div class=f><b>पूरी कहानी · EP 2 देखो</b><br>Photos: Wikimedia Commons (CC BY-SA) · बाकी AI illustrations</div>', 140)}
        for i, *_ in caps:
            items["c" + i] = (f'<div class=c><div>{SEG[i]["caption"]}</div></div>', 330)
        pngs(items, d)
        # picture: cut + concat
        lst = []
        for n, (a, b) in enumerate(parts):
            p = d / f"p{n}.mp4"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a:.3f}", "-i", film, "-t", f"{b - a:.3f}", "-an",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", "30", str(p)], check=True)
            lst.append(f"file '{p}'")
        (d / "l.txt").write_text("\n".join(lst))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(d / "l.txt"), "-c", "copy", str(d / "pic.mp4")], check=True)
        # sound
        if S["audio"] == "mix":
            a, b = parts[0]
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a}", "-t", f"{b - a}", "-i", str(HERE / "audio/ep2_mix.wav"),
                            "-af", f"afade=t=in:d=0.3,afade=t=out:st={b - a - 1.2}:d=1.2", str(d / "snd.wav")], check=True)
        else:
            nar = [f"[0]atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,afade=t=in:d=0.05,afade=t=out:st={b - a - .08:.3f}:d=0.08[n{k}]" for k, (a, b) in enumerate(parts)]
            fc = ";".join(nar) + ";" + "".join(f"[n{k}]" for k in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[v];" \
                 f"[1]atrim=0:{T:.3f},volume=-30dB,afade=t=in:d=1,afade=t=out:st={T - 2:.3f}:d=2[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[o]"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(HERE / "audio/narration.m4a"), "-i", str(SCORE),
                            "-filter_complex", fc, "-map", "[o]", "-ar", "48000", str(d / "snd.wav")], check=True)
        # compose
        inp = ["-i", str(d / "pic.mp4"), "-i", str(d / "snd.wav"), "-i", str(d / "title.png"), "-i", str(d / "foot.png")]
        for i, *_ in caps:
            inp += ["-i", str(d / f"c{i}.png")]
        fc = ("[0]crop=1920:890:0:0,split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=26:2,eq=brightness=-.28:saturation=1.2[bg];"
              "[b]scale=1080:500[fg];[bg][fg]overlay=0:560[v0];[v0][2]overlay=0:150[v1];[v1][3]overlay=0:1700[v2]")
        last = "v2"
        for k, (i, s, e) in enumerate(caps):
            fc += f";[{last}][{4 + k}]overlay=0:1130:enable='between(t,{s:.2f},{e:.2f})'[w{k}]"
            last = f"w{k}"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex", fc, "-map", f"[{last}]", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-t", f"{T:.3f}", "-movflags", "+faststart", out], check=True)
        print(out, f"{T:.1f}s", len(caps), "captions")


if __name__ == "__main__":
    main(*sys.argv[1:4])
