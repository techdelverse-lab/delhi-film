# delhi-film

Source files for the documentary on Delhi's history (Hindi version, narrated by "Aman").
Archive photos are free-licensed; see `delhi/credits.md`.

## Uploading the project from Windows (no Git needed)

1. On GitHub, open this repo → **Add file → Upload files**.
2. Drag in the `delhi_hi` and `delhi` folders (whole folders can be dragged in Chrome or Edge).
3. Leave out rendered videos (`*.mp4`) and any frame/cache folders: GitHub's web upload refuses files over 25 MB,
   and the cloud rebuilds them anyway.
4. Click **Commit changes**.

If a folder has more than 100 files, upload it in a few batches.

## Needed files

- `delhi_hi/script.json`, `delhi_hi/beats.md`
- `delhi_hi/audio/narration.m4a`, `delhi_hi/audio/timing.json`, `delhi_hi/audio/mix.m4a`
- `delhi_hi/out/delhi_hindi.srt`
- `delhi_hi/finish_hindi.py`, `delhi_hi/make_reel.py`, and any other `.py` files in the project
- the archive photos folder and `delhi/credits.md`
