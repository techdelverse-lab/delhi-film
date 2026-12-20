"""Cut the 9:16 Instagram reel "दिल्ली बसी है / 8 बार" from the film's own scene, rendered natively at 1080x1920.
Each range is a stretch of narration lines; the camera is pushed in (REEL_ZOOM) so the 16:9 framing fills a tall frame.
Run from the project:  python3 reel/build_reel.py"""
import json, os, subprocess, sys

R = os.path.expanduser("~/.claude/skills/cinematic-film/scripts/render.py")
ZOOM = "1.6"
GROUPS = [(4, 5), (12,), (22, 23), (27,), (29,), (33,), (37, 38), (54,), (62, 63, 64)]   # hook, 8 cities, close
PAD = 0.25
segs = {s["id"]: s for s in json.load(open("audio/timing.json"))["segments"]}
dur_total = json.load(open("audio/timing.json"))["total_duration"]

ranges, place, t_new = [], [], 0.0
for g in GROUPS:
    a = segs[g[0]]["start"] - PAD
    b = min(segs[g[-1]]["end"] + (1.8 if g[-1] == 64 else PAD), dur_total)
    for i in g:
        place.append(f"{i}:{t_new + segs[i]['start'] - a:.3f}")
    ranges.append((a, b)); t_new += b - a
print(f"reel length {t_new:.1f}s from {len(ranges)} ranges")

os.makedirs("reel/parts", exist_ok=True)
env = dict(os.environ, REEL_ZOOM=ZOOM)
for k, (a, b) in enumerate(ranges):
    out = f"reel/parts/v{k:02d}.mp4"
    if not os.path.exists(out):
        subprocess.run([sys.executable, R, "--project", ".", "--size", "1080x1920", "--t0", f"{a:.3f}", "--t1", f"{b:.3f}",
                        "--out", out, "--crf", "16"], env=env, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", "audio/mix.m4a",
                    "-af", f"afade=t=in:d=0.04,afade=t=out:st={b - a - 0.06:.3f}:d=0.06", "-ar", "48000", "-ac", "2",
                    f"reel/parts/a{k:02d}.wav"], check=True)

with open("reel/parts/list.txt", "w") as f:
    f.writelines(f"file 'v{k:02d}.mp4'\n" for k in range(len(ranges)))
with open("reel/parts/alist.txt", "w") as f:
    f.writelines(f"file 'a{k:02d}.wav'\n" for k in range(len(ranges)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "reel/parts/list.txt", "-c", "copy", "reel/parts/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "reel/parts/alist.txt", "reel/parts/audio.wav"], check=True)

# captions on the reel timeline, plus the title card for the first 3.2 s
subprocess.run([sys.executable, "captions/make_ass.py", "--project", ".", "--w", "1080", "--h", "1920", "--max", "30",
                "--size", "66", "--margin", "430", "--segments", ",".join(place), "--out", "reel/reel.ass",
                "--srt", "reel/reel.srt"], check=True)
with open("reel/reel.ass") as f:
    ass = f.read()
ass = ass.replace("[Events]", "Style: Title,Noto Sans Devanagari,118,&H00F2FAFF,&H000000FF,&H00101418,&H00000000,-1,0,0,0,100,100,0,0,1,6,3,8,60,60,250,1\n"
                  "Style: Title2,Noto Sans Devanagari,170,&H002E2ED8,&H000000FF,&H00F2FAFF,&H00000000,-1,0,0,0,100,100,0,0,1,7,3,8,60,60,400,1\n\n[Events]")
ass = ass.replace("[V4+ Styles]\n", "[V4+ Styles]\n", 1)
ass += ("Dialogue: 1,0:00:00.00,0:00:03.40,Title,,0,0,0,,{\\fad(150,300)}दिल्ली बसी है\n"
        "Dialogue: 1,0:00:00.35,0:00:03.40,Title2,,0,0,0,,{\\fad(150,300)}8 बार\n")
# the two extra styles must sit inside [V4+ Styles], before [Events]
open("reel/reel.ass", "w").write(ass)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "reel/parts/video.mp4", "-i", "reel/parts/audio.wav", "-map", "0:v", "-map", "1:a",
                "-vf", "ass=reel/reel.ass", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart",
                "out/delhi_reel_8_baar_9x16.mp4"], check=True)
print("wrote out/delhi_reel_8_baar_9x16.mp4")
