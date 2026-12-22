#!/usr/bin/env python3
"""Map ElevenLabs word timestamps (per take) onto the finished narration timeline -> hf/assets/words.js"""
import json
rep = json.load(open('audio/lines/split_report.json'))
seg = {s['id']: s for s in json.load(open('audio/timing.json'))['segments']}
W = json.load(open('audio/elevenlabs_words_v4.json'))
out = []
for r in rep:
    ws = [w for w in (W.get(r['take']) or []) if w.get('type') == 'word' and r['start'] - 0.02 <= w['start'] < r['end']]
    if not ws:
        continue
    off = seg[r['id']]['start'] - ws[0]['start']
    out += [{'id': r['id'], 'w': w['text'], 't': round(w['start'] + off, 3)} for w in ws]
open('hf/assets/words.js', 'w').write('window.WORDS=' + json.dumps(out, ensure_ascii=False) + ';')
for o in out:
    if o['id'] in (2, 3, 4, 5, 6, 7, 9, 10, 13, 14, 15):
        print(o['id'], o['t'], o['w'])
