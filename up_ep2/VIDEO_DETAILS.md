# EP2 · Uttar Pradesh — full details

Hinglish (Delhi-style) documentary on the last 1000 years of Uttar Pradesh, its geography and its cities, plus two 9:16 shorts cut from it.
Built in code: HyperFrames composition in `up_ep2/hf/` (GSAP + SVG map), narration by ElevenLabs, sound mixed by `tools/mix_audio.py`.

---

## 1. At a glance

| | Full film | Short 1 | Short 2 |
|---|---|---|---|
| Title | उत्तर प्रदेश: 1000 साल की कहानी | UP के शहर और उनकी पहचान | UP के 1000 साल, 60 सेकंड में |
| Length | 8:25 (504.6 s) | ~1:12 | ~1:14 |
| Format | 16:9, 1920×1080, 30 fps, H.264 + AAC | 9:16, 1080×1920, 30 fps | 9:16, 1080×1920, 30 fps |
| Captions | Hindi, burned in | Hindi, large, burned in | Hindi, large, burned in |
| Loudness | −15 LUFS | −15 LUFS (film mix) | −14 LUFS |
| File | `up_ep2/out/ep2_uttar_pradesh_1080p.mp4` | `up_ep2/out/ep2_short_cities_9x16.mp4` | `up_ep2/out/ep2_short_1000saal_9x16.mp4` |

MP4s are not in git (too large). Re-render from the repo (section 7).

## 2. Story

**Hook:** Maha Kumbh 2025 — 66 crore people in 45 days, about twice the USA. If UP were a country it would be the 6th most populous in the world. *“तो UP बना कैसे?”*

**Arc:** geography (Terai, Doab, Bundelkhand, the rivers, the sangam) → Kannauj and the triangular struggle → Mahmud of Ghazni, Chandawar 1194 → Delhi Sultanate, Jaunpur's Sharqi sultans, Kabir → Mughals: Agra, Fatehpur Sikri, Ilahabad, Tulsidas, Taj Mahal → Awadh's Nawabs, Lucknow, Bara Imambara → 1857 → United Provinces 1902, freedom struggle → Uttar Pradesh 1950, Uttarakhand 2000 → the cities and what each is known for → “पर गंगा? वो वैसे ही बहती रही।” → EP 3?

## 3. Look

- Style: photoreal stills with slow camera moves, an animated SVG map of India (India's official boundary, full J&K and Ladakh), big condensed type, Hindi captions.
- 41 AI scene illustrations (GPT Image, 16:9) + 5 real Commons photos (Taj Mahal, Atala Masjid, Residency Lucknow, Jhansi Fort, Dashashwamedh Ghat). Every AI image carries an **AI ILLUSTRATION** tag; no real person is shown with an identifiable face.
- Map beats: neighbours, UP regions, Kannauj triangular struggle, Ghazni raid route, Delhi sultans, Jaunpur, Agra/Fatehpur Sikri, Ilahabad, Awadh, Faizabad → Lucknow, the 1857 spread, United Provinces (with today's Uttarakhand), the 2000 split, city pins.
- Year badge under the logo tracks the date through the history chapters; a mini UP map pins each city in the montage.

## 4. Sound

- Narration: ElevenLabs **eleven_v4**, voice “Viraj – Dramatic, Powerful and Epic” — expressive Delhi-style Hinglish. The spoken script (`script.json` → `spoken`) writes every name in Devanagari (कन्नौज, आसफ़ुद्दौला, शर्क़ी, शीराज़-ए-हिंद, बेगम हज़रत महल, अशफ़ाक़ उल्ला …) so they are said the Hindi/Urdu way, with v4 audio tags ([dramatically], [excited], [mischievously], [softly] …) for delivery. On-screen captions keep the Roman spellings.
- No pause at chapter changes: takes are joined with a 0.6 s gap, and each chapter card plays for ~2 s over the start of the next line instead of holding the voice.
- Music: the EP1 score, extended to 8:25 with a crossfade; −23 dB under the voice (raised 20% after review), ducked 10 dB more while he speaks.
- Effects: synthesised soft whooshes, hits, ticks and low booms on chapter cards, year stamps and map moves (no starting whoosh). Master: −15 LUFS.

## 5. YouTube chapters

```
0:00 Cold open — Maha Kumbh 2025, UP in numbers
0:34 Chapter 1 · भूगोल (geography, rivers, sangam)
1:34 Chapter 2 · Kannauj की लड़ाई (1000–1194)
2:18 Chapter 3 · सल्तनत (1194–1526)
2:54 Chapter 4 · Mughal (1526–1720)
3:51 Chapter 5 · Awadh के Nawab (1722–1856)
4:49 Chapter 6 · 1857
5:20 Chapter 7 · United Provinces (1902–1947)
6:06 Chapter 8 · Uttar Pradesh (1947–आज)
6:38 Chapter 9 · UP के शहर
7:51 अंत — गंगा बहती रही
```

## 6. Narration, line by line

| # | Time | Line |
|---|---|---|
| 1 | 0:01 | 2025, Prayagraj. Maha Kumbh. |
| 2 | 0:05 | सरकारी आँकड़ों के हिसाब से, 45 दिन में करीब 66 करोड़ लोग आए। |
| 3 | 0:11 | 66 करोड़, यार! ये तो America की आबादी का लगभग दोगुना है। |
| 4 | 0:16 | और ये सब हुआ एक ही state में। Uttar Pradesh. |
| 5 | 0:20 | अगर UP एक अलग देश होता, तो आबादी में दुनिया के top six में आता। |
| 6 | 0:25 | करीब 24 करोड़ लोग। Brazil से भी ज़्यादा। |
| 7 | 0:28 | तो चलो, आज समझते हैं, UP बना कैसे। पिछले एक हज़ार साल की कहानी, बिल्कुल सीधी भाषा में। |
| 8 | 0:36 | पहले थोड़ी geography. Map देखो। |
| 9 | 0:39 | UP का area है करीब 2 लाख 41 हज़ार square kilometre। India का चौथा सबसे बड़ा state। |
| 10 | 0:46 | 75 districts, 18 divisions। |
| 11 | 0:49 | ऊपर Nepal का border और Himalaya की तराई। |
| 12 | 0:52 | नीचे Bundelkhand का पथरीला पठार। |
| 13 | 0:55 | और बीच में? दुनिया की सबसे उपजाऊ ज़मीनों में से एक। गंगा-यमुना का दोआब। |
| 14 | 1:01 | गंगा, यमुना, घाघरा, गोमती, सरयू, सब नदियाँ यहीं से होकर बहती हैं। |
| 15 | 1:08 | और Prayagraj में गंगा और यमुना मिलती हैं। संगम। |
| 16 | 1:13 | इसीलिए UP देश में सबसे ज़्यादा गेहूँ और गन्ना उगाता है। |
| 17 | 1:17 | और UP के पड़ोस में? Delhi और आठ states, ऊपर से Nepal। |
| 18 | 1:23 | अंदर भी अलग-अलग इलाके हैं। पश्चिमी UP, Braj, Rohilkhand, Awadh, Purvanchal, Bundelkhand। |
| 19 | 1:30 | हर इलाके की बोली अलग, खाना अलग, अंदाज़ अलग। |
| 20 | 1:35 | अब चलते हैं एक हज़ार साल पीछे। सन 1000 के आसपास। |
| 21 | 1:41 | उस time North India का सबसे बड़ा prize था, Kannauj। |
| 22 | 1:46 | सदियों तक तीन बड़ी ताक़तें Kannauj के लिए लड़ती रहीं। History की books इसे कहती हैं, triangular struggle। |
| 23 | 1:54 | फिर 1018 में Ghazni से आया Mahmud। |
| 24 | 1:58 | Mathura लूटा, Kannauj लूटा, और खज़ाना लेकर वापस चला गया। |
| 25 | 2:02 | उसके बाद Gahadavala राजाओं ने Kannauj और Varanasi को फिर से संभाला। |
| 26 | 2:07 | पर 1194 में, Chandawar की लड़ाई में, Muhammad Ghori ने राजा Jaichand को हरा दिया। |
| 27 | 2:13 | और यहाँ से, ये पूरा इलाका Delhi के sultans के हाथ में चला गया। |
| 28 | 2:18 | अगले दो सौ साल UP, Delhi Sultanate का हिस्सा रहा। |
| 29 | 2:22 | पर 1394 में Jaunpur में एक अलग सल्तनत खड़ी हो गई। Sharqi Sultanate। |
| 30 | 2:29 | Jaunpur इतना शानदार बना कि उसे कहा गया, Shiraz-e-Hind। |
| 31 | 2:35 | वहाँ की Atala Masjid आज भी खड़ी है, 1408 से। |
| 32 | 2:39 | इसी दौर में Varanasi में एक जुलाहा, दोहे लिख रहा था। Kabir। |
| 33 | 2:44 | Kabir ने कहा, पोथी पढ़ि पढ़ि जग मुआ, पंडित भया न कोय। |
| 34 | 2:50 | सीधी बात, no filter। बिल्कुल UP वाला style। |
| 35 | 2:55 | 1526, Panipat। Babur जीता, और Mughal आ गए। |
| 36 | 3:00 | और Mughals का असली power centre बना, Agra। |
| 37 | 3:04 | Akbar ने Agra में लाल पत्थर का क़िला बनवाया। |
| 38 | 3:07 | फिर Agra के पास एक पूरा नया शहर बसा दिया, Fatehpur Sikri। |
| 39 | 3:13 | और Prayag में गंगा-यमुना के संगम पर एक क़िला बनवाया, और शहर का नाम पड़ा Ilahabad। |
| 40 | 3:19 | उसी दौर में, 1574 में, Tulsidas ने Ramcharitmanas लिखनी शुरू की। Awadhi में, आम लोगों की भाषा में। |
| 41 | 3:27 | आज भी उत्तर भारत के लाखों घरों में वही चौपाइयाँ गाई जाती हैं। |
| 42 | 3:32 | फिर आए Shah Jahan। उनकी बेगम Mumtaz Mahal की मौत 1631 में हुई। |
| 43 | 3:38 | और उनकी याद में Yamuna किनारे बना, Taj Mahal। |
| 44 | 3:42 | करीब बीस साल लगे। आज दुनिया इसे सात अजूबों में गिनती है। |
| 45 | 3:47 | पर Aurangzeb के बाद Mughal कमज़ोर हुए, और UP में नई ताक़तें उठीं। |
| 46 | 3:52 | 1722 में Saadat Khan को Awadh का governor बनाया गया। |
| 47 | 3:56 | धीरे-धीरे Awadh के Nawab, लगभग आज़ाद हो गए। |
| 48 | 4:00 | पहले capital थी Faizabad। फिर 1775 में Nawab Asaf-ud-Daula, capital ले आए Lucknow। |
| 49 | 4:08 | 1784 में भयंकर अकाल पड़ा। Nawab ने काम देने के लिए बनवाया, Bara Imambara। |
| 50 | 4:16 | कहते हैं, दिन में लोग बनाते थे, और रात में दूसरे लोग उसे तोड़ते थे, ताकि काम चलता रहे। |
| 51 | 4:23 | तभी से कहावत बनी, जिसको न दे मौला, उसको दे Asaf-ud-Daula। |
| 52 | 4:28 | Lucknow की पहचान बनी तहज़ीब। पहले आप, पहले आप। |
| 53 | 4:33 | कबाब, chikankari, kathak, thumri। सब इसी दरबार में फले-फूले। |
| 54 | 4:38 | पर 1856 में British ने Awadh पर कब्ज़ा कर लिया, और आख़िरी Nawab Wajid Ali Shah को Calcutta भेज दिया। |
| 55 | 4:46 | और ठीक एक साल बाद, सब फट पड़ा। |
| 56 | 4:50 | 10 May 1857। Meerut। |
| 57 | 4:54 | सिपाहियों ने बगावत कर दी। और आग पूरे UP में फैल गई। |
| 58 | 4:58 | वैसे, Mangal Pandey भी UP के ही थे। Ballia के। |
| 59 | 5:02 | Kanpur में Nana Sahib ने मोर्चा संभाला। |
| 60 | 5:05 | Lucknow में Begum Hazrat Mahal ने अंग्रेज़ों को महीनों घेर कर रखा। |
| 61 | 5:09 | और Jhansi में? Rani Lakshmibai। ख़ूब लड़ी मर्दानी, वो तो झाँसी वाली रानी थी। |
| 62 | 5:16 | बगावत दबा दी गई। पर अब India सीधे British Crown के हाथ में था। |
| 63 | 5:21 | British ने इलाकों को जोड़ा, और 1902 में नाम रखा, United Provinces of Agra and Oudh। |
| 64 | 5:28 | short में, U.P.। नाम आज तक वही चल रहा है। |
| 65 | 5:33 | Kanpur में mills लगीं, इतनी कि उसे Manchester of the East कहा जाने लगा। |
| 66 | 5:39 | Allahabad बना politics का centre। Nehru family का घर, Anand Bhawan, यहीं था। |
| 67 | 5:45 | 1922 में Gorakhpur के Chauri Chaura में हिंसा हुई, और Gandhi जी ने पूरा Non-Cooperation movement रोक दिया। |
| 68 | 5:52 | 1925 में Kakori के पास, Bismil और Ashfaqulla ने British खज़ाने वाली train रोक ली। |
| 69 | 5:59 | और 1931 में, Allahabad के Alfred Park में, Chandrashekhar Azad आख़िरी दम तक लड़े। |
| 70 | 6:06 | 1947 में आज़ादी मिली। |
| 71 | 6:09 | और 24 January 1950 को United Provinces का नया नाम हुआ, Uttar Pradesh। |
| 72 | 6:16 | मज़े की बात देखो, short form वही रहा। U.P.! |
| 73 | 6:19 | Capital बनी Lucknow, और पहले Chief Minister बने Govind Ballabh Pant। |
| 74 | 6:24 | और Delhi की गद्दी का रास्ता? वो UP से होकर जाता है। |
| 75 | 6:28 | अब तक नौ Prime Ministers, UP की seats से जीतकर Parliament पहुँचे हैं। |
| 76 | 6:33 | फिर साल 2000 में, पहाड़ी इलाका अलग हुआ, और बना नया state, Uttarakhand। |
| 77 | 6:39 | अब असली मज़ा। UP के शहर। हर शहर की अपनी एक पहचान है। |
| 78 | 6:44 | Lucknow, capital। नवाबी अंदाज़, और Tunday के कबाब। |
| 79 | 6:49 | Kanpur, industry का शहर। Leather और mills। |
| 80 | 6:54 | Varanasi, दुनिया के सबसे पुराने ज़िंदा शहरों में से एक। Ghats, Ganga aarti, और Banarasi saree। |
| 81 | 7:01 | Prayagraj, संगम और Kumbh का शहर। |
| 82 | 7:04 | Agra, Taj Mahal, और Agra का पेठा। |
| 83 | 7:07 | Ayodhya, भगवान राम की नगरी। |
| 84 | 7:09 | Mathura और Vrindavan, Krishna की नगरी, और यहाँ की Holi तो world famous है। |
| 85 | 7:15 | Kannauj, जहाँ से हमने कहानी शुरू की थी, आज India की perfume capital है। इत्र का शहर। |
| 86 | 7:21 | Firozabad की चूड़ियाँ। इसे कहते हैं सुहाग नगरी। |
| 87 | 7:25 | Moradabad का पीतल। पीतल नगरी। |
| 88 | 7:28 | Aligarh के ताले, और Aligarh Muslim University। |
| 89 | 7:31 | Meerut, cricket bats और sports goods। |
| 90 | 7:34 | Bhadohi के carpets, जो पूरी दुनिया में जाते हैं। |
| 91 | 7:38 | और Bareilly? अरे, वहीं तो झुमका गिरा था! |
| 92 | 7:41 | Malihabad का दशहरी आम, Saharanpur की लकड़ी की नक्काशी। |
| 93 | 7:45 | और Noida? दुनिया की सबसे बड़ी mobile phone factories में से एक यहीं है। |
| 94 | 7:51 | तो ये है UP। एक हज़ार साल में Kannauj से Lucknow तक। |
| 95 | 7:57 | Sultans आए, Mughals आए, Nawab आए, अंग्रेज़ आए। |
| 96 | 8:01 | राजा बदले, नाम बदले, capital बदली, border भी बदले। |
| 97 | 8:05 | पर गंगा? वो वैसे ही बहती रही। |
| 98 | 8:08 | और UP भी, बस वैसे ही चलता रहा। अपने style में। |
| 99 | 8:12 | अगले episode में, किस state की कहानी सुनना चाहोगे? Comment में बताओ। |

## 7. Shorts

**Short 1 — UP के शहर और उनकी पहचान (~72 s).** The city montage (lines 77–93): Lucknow, Kanpur, Varanasi, Prayagraj, Agra, Ayodhya, Mathura-Vrindavan, Kannauj, Firozabad, Moradabad, Aligarh, Meerut, Bhadohi, Bareilly, Malihabad, Saharanpur, Noida. Film audio, continuous music.

**Short 2 — UP के 1000 साल, 60 सेकंड में (~74 s).** Lines 21, 23, 26, 35, 43, 48, 56, 61, 63, 71, 72, 76, 97, 98: Kannauj → Mahmud 1018 → 1194 → Panipat 1526 → Taj → Lucknow 1775 → Meerut 1857 → Jhansi → United Provinces 1902 → Uttar Pradesh 1950 → U.P. = U.P. → Uttarakhand 2000 → “पर गंगा…”. Narration re-cut over a continuous score.

Layout for both: title on top, the film's picture (cropped above its captions) in the middle on a blurred copy of itself, large Hindi captions below, credit line at the foot. Built by `tools/make_short.py`.

## 8. Ready-to-post copy

### YouTube (full film)

**Title options**
1. उत्तर प्रदेश: 1000 साल की कहानी | Kannauj से Lucknow तक
2. UP बना कैसे? 1000 साल, 9 चैप्टर, 8 मिनट | Uttar Pradesh History in Hindi
3. Sultans, Mughals, Nawabs, अंग्रेज़ — और UP वैसे ही चलता रहा

**Description**
```
Maha Kumbh में 66 करोड़ लोग। अगर UP एक देश होता, तो दुनिया में छठे नंबर पर होता।
पर UP बना कैसे?
Kannauj की लड़ाई से लेकर Delhi Sultanate, Jaunpur, Mughal Agra, Awadh के Nawab, 1857, United Provinces
और 1950 में Uttar Pradesh तक — पिछले 1000 साल की कहानी, बिल्कुल सीधी भाषा में।
और आख़िर में UP के शहर: Lucknow के कबाब से Firozabad की चूड़ियों तक।

0:00 Cold open — Maha Kumbh 2025, UP in numbers
0:34 Chapter 1 · भूगोल (geography, rivers, sangam)
1:34 Chapter 2 · Kannauj की लड़ाई (1000–1194)
2:18 Chapter 3 · सल्तनत (1194–1526)
2:54 Chapter 4 · Mughal (1526–1720)
3:51 Chapter 5 · Awadh के Nawab (1722–1856)
4:49 Chapter 6 · 1857
5:20 Chapter 7 · United Provinces (1902–1947)
6:06 Chapter 8 · Uttar Pradesh (1947–आज)
6:38 Chapter 9 · UP के शहर
7:51 अंत — गंगा बहती रही

अगला episode किस state पर? Comment में बताओ 👇

Photos: Wikimedia Commons contributors (CC BY-SA) — Yann / King of Hearts (Taj Mahal), Rangan Datta Wiki (Atala Masjid),
Dey.sandip (Residency, Lucknow), Pinakpani (Jhansi Fort), Maskaravivek (Dashashwamedh Ghat). Other images: AI illustrations.
Maps: Natural Earth. Voice: ElevenLabs.

#UttarPradesh #UPHistory #इतिहास #IndianHistory #Lucknow #Varanasi #Awadh #1857 #HindiDocumentary
```
**Tags:** uttar pradesh history, up history in hindi, उत्तर प्रदेश का इतिहास, kannauj history, awadh nawab, lucknow history, jaunpur sharqi, 1857 revolt up, united provinces, up cities famous for, hindi documentary

### Short 1 caption
```
UP के हर शहर की अपनी पहचान 🏙️
Lucknow के कबाब, Firozabad की चूड़ियाँ, Moradabad का पीतल, Bareilly का झुमका…
आपका शहर कौन-सा है? Comment में बताओ 👇
पूरी कहानी: EP 2 (link in bio)
#UttarPradesh #UPKeShehar #Lucknow #Varanasi #Agra #Kanpur #HindiReels #IndianCities
```

### Short 2 caption
```
1000 साल, 60 सेकंड में — Uttar Pradesh 🕰️
Kannauj से Lucknow तक: Sultans आए, Mughals आए, Nawab आए, अंग्रेज़ आए… पर गंगा वैसे ही बहती रही।
पूरी कहानी: EP 2 (link in bio)
#UttarPradesh #UPHistory #इतिहास #IndianHistory #HistoryShorts #HindiReels
```

## 9. Credits

See `up_ep2/CREDITS.md`.

## 10. How to rebuild

```bash
cd up_ep2/hf
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -o ../out/ep2_video.mp4 --quality delivery --fps 30 .
cd .. && python3 tools/mix_audio.py --music <EP1 score extended to 504.6 s> --cues audio/cues.json --t1 504.6 \
        --out audio/ep2_mix.wav --music-db -23 --duck-db -10
ffmpeg -i out/ep2_video.mp4 -i audio/ep2_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out/ep2_uttar_pradesh_1080p.mp4
python3 tools/make_short.py cities  out/ep2_uttar_pradesh_1080p.mp4 out/ep2_short_cities_9x16.mp4
python3 tools/make_short.py history out/ep2_uttar_pradesh_1080p.mp4 out/ep2_short_1000saal_9x16.mp4
```
