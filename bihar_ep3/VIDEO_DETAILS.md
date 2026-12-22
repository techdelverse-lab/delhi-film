# EP 3 · Bihar — ढाई हज़ार साल की कहानी

Channel: **XSifar** · "Jitna Jaana, Utna Anjaana"
Format: 1920x1080, 30 fps, about 9:25. One 9:16 reel of about 1:08.

## Files

| File | What |
| --- | --- |
| `out/ep3_bihar_1080p_share.mp4` | Full film, 1080p, with the final mix (upload this one) |
| `out/ep3_bihar_720p.mp4` | Smaller copy for phones and quick sharing |
| `out/ep3_reel_cities_9x16.mp4` | The reel: Bihar's cities and food |
| `POST_COPY.txt` | Titles, descriptions, chapters, tags and settings, ready to paste |
| `CREDITS.md` | Every image source and licence |

## Story (10 parts)

| Time | Part | What it covers |
| --- | --- | --- |
| 0:00 | Cold open | Nalanda burns, c. 1193. Then: Buddha, Mahavira, and the names (Chanakya, Chandragupta, Ashoka, Aryabhata, Guru Gobind Singh). Title card. |
| 0:39 | 1 · Bhugol | Bihar on the India map, UP to the west, the Ganga entering. North and south Bihar, area and districts, neighbours (Nepal, Jharkhand, Bengal, UP), rivers (Gandak, Bagmati, Kosi, Son). The Kosi as "Bihar ka Shok". Crops. The name, from *vihara*. |
| 1:39 | 2 · Magadh | The 16 Mahajanapadas on the map. Magadh and Rajgir, the Vaishali assembly, Mahavira, Buddha at Bodh Gaya. |
| 2:26 | 3 · Maurya | Pataliputra, Chanakya and Chandragupta, Megasthenes' 570 towers and 64 gates, Ashoka's empire on the map, Kalinga, the pillars and the National Emblem. |
| 3:18 | 4 · Gyaan ki Dharti | The Gupta Empire, Aryabhata at 23, π ≈ 3.1416, Nalanda, Xuanzang, Vikramshila. |
| 4:16 | 5 · Sher Shah | Nalanda and Vikramshila destroyed, Farid becomes Sher Shah, Chausa and Kannauj, the rupiya, the GT Road, the Sasaram tomb, Patna and Takht Sri Patna Sahib. |
| 5:14 | 6 · Company Raaj | Buxar 1764, the famine of 1770, Golghar, Babu Veer Kunwar Singh in 1857 and Jagdishpur. |
| 6:09 | 7 · Naya Bihar | The Bengal Presidency map, 22 March 1912 (Bihar Diwas), Orissa separates in 1936, Champaran 1917, Dr. Rajendra Prasad from Ziradei. |
| 6:54 | 8 · Aaj ka Bihar | JP and Sampoorna Kranti in 1974, the Jharkhand split on 15 Nov 2000, Bihar's people, Chhath. |
| 7:41 | 9 · Shehar | Patna, Gaya, Rajgir, Nalanda, Bhagalpur, Muzaffarpur, Madhubani, makhana, Sitamarhi, Sasaram and Munger, Sonepur. Then the food: litti-chokha, sattu, tilkut, khaja. |
| 8:48 | End | Ganga flowing on to Bengal, "agla state?", Jitna Jaana, Utna Anjaana, Subscribe. |

## Look and sound

- **Pictures:** 34 photoreal AI illustrations, each tagged "AI ILLUSTRATION". Seven artworks from The Cleveland Museum of Art (CC0) appear as framed prints over a blurred copy, with an on-screen credit.
- **Maps:** animated SVG maps with India's official boundary. They show the Bihar highlight, rivers drawn on the narrator's words, the neighbour states, the Mahajanapadas, Ashoka's empire arrows, the Bengal Presidency in 1912 and 1936, and the Jharkhand split.
- **Text:** chapter cards show a Roman title with Devanagari under it (e.g. MAGADH / मगध). They overlay the narration, so there is no pause. Name tags, year stamps and chips appear on the spoken word.
- **Subtitles:** burned in, in Roman Hinglish.
- **Voice:** Viraj (ElevenLabs eleven_v4), expressive and inviting, sped up 10%.
- **Music and effects:** the EP1 score, extended and kept low (-23 dB, ducked under the voice). The effects are a soft boom on chapter cards, a light hit on year stamps and big words, and a very quiet whoosh on map entries; there is no whoosh at the start.

## Reel

The reel is "BIHAR के शहर और उनका खाना" (Bihar's cities and their food). It is the Chapter 9 city tour, from the city map to the litti-chokha "pizza bhool jaaoge" line. The layout is a title on top, the film's picture in the middle over a blurred copy, big captions below, and a credit line at the foot.

## How it was built

```bash
# narration (from bihar_ep3/)
python3 make_script.py && python3 captions_hinglish.py && python3 spoken_engaging.py
python3 ~/.claude/skills/cinematic-film/scripts/split_takes.py --project bihar_ep3 --gap 0.4 --take-gap 0.6
python3 ~/.claude/skills/cinematic-film/scripts/build_narration.py --project bihar_ep3 --lead 1.5 --tail 8
python3 hf/tools/word_times.py          # word timings -> hf/assets/words.js
# picture
cd hf && node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o ../out/ep3_video.mp4 --quality delivery --fps 30 .
# sound
python3 tools/mix_audio.py --music audio/score_ext.wav --cues audio/cues.json --t1 566 --music-db -23 --duck-db -10 --out audio/ep3_mix.wav
ffmpeg -i out/ep3_video.mp4 -i audio/ep3_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out/ep3_bihar_1080p.mp4
python3 tools/make_short.py reel out/ep3_bihar_1080p.mp4 out/ep3_reel_cities_9x16.mp4
```

The visuals are in `hf/assets/beats.js`. Every beat is timed from `audio/timing.json` and the narrator's word timings, so a new voice re-times the film by itself.
