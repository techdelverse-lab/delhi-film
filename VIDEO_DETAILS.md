# Delhi documentary — full details

Hindi documentary on the history of Delhi ("दिल्ली आठ बार बसी है"), plus a 57-second Instagram reel cut from it.
Everything here was built in code (cinematic-film skill) from the files in `delhi_hi/`.

---

## 1. At a glance

| | Full film | Reel / Short |
|---|---|---|
| Title | दिल्ली: आठ बार बसी, आज भी ज़िंदा | दिल्ली बसी है / 8 बार |
| Length | 4:11 (250.8 s) | 0:57 (56.9 s) |
| Format | 16:9, 1920×1080, 30 fps, H.264 + AAC 192 kbps | 9:16, 1080×1920, 30 fps, H.264 + AAC 192 kbps |
| Language | Hindi narration, Hindi captions burned in | Hindi narration, Hindi captions + title card |
| Loudness | −15 LUFS, −1.5 dBTP | −14 LUFS (Instagram/Shorts standard) |
| Final file | `delhi_hi/out/delhi_film_hindi_final_1080p.mp4` (456 MB) | `delhi_hi/out/delhi_reel_8_baar_9x16.mp4` (118 MB) |
| Preview file | `delhi_hi/out/delhi_film_hindi_final_720p.mp4` (28 MB) | `delhi_hi/out/delhi_reel_8_baar_preview.mp4` (8 MB) |
| Caption file | `delhi_hi/captions/hindi.srt` | `delhi_hi/reel/reel.srt` |

The MP4s are not in git (too large); they live in the cloud workspace and can be re-rendered from the repo (section 9).

---

## 2. Story

**Hook:** 14 August 1947, midnight — a new country wakes up in Delhi. But this city had woken up, and been destroyed, many times before. *“कहते हैं, दिल्ली आठ बार बसी है।”*

**Arc:** the eight cities of Delhi, in order, each with its builder, then the city's survival through invasions, 1857, Partition and today.

| # | City | Built by | When |
|---|---|---|---|
| 1 | Lal Kot / Qila Rai Pithora | Tomar Rajputs, then Prithviraj Chauhan | 11th–12th c. |
| 2 | Siri | Alauddin Khilji | c. 1303 |
| 3 | Tughlaqabad | Ghiyasuddin Tughlaq | 1321 |
| 4 | Jahanpanah | Muhammad bin Tughlaq | c. 1326 |
| 5 | Firozabad | Firoz Shah Tughlaq | 1354 |
| 6 | Dinpanah (Purana Qila) | Humayun / Sher Shah Suri | 1533–45 |
| 7 | Shahjahanabad (Old Delhi) | Shah Jahan | 1639 |
| 8 | New Delhi | Lutyens & Baker | inaugurated 1931 |

**Ending:** a chalk tally of the eight cities is struck through on *“सब आए, और सब चले गए।”*, then the big **DELHI** title lands on *“दिल्ली आज भी यहीं है। ज़िंदा, धड़कती हुई।”* and the camera pulls back to show the whole wall.

---

## 3. Look and visual style

- **Style:** "evidence wall" documentary — one continuous camera moving over a dark textured wall of pinned archive prints, red/yellow label tapes, stamps, chalk marks and a large paper map of India. No cuts: every scene is a camera move.
- **Grade:** sepia on all photos, film grain, soft vignette, spotlight on the subject of each shot.
- **Typography:** Bebas Neue (on-screen English labels like `CITY 7 · 1639`), handwritten font for notes, Noto Sans Devanagari for Hindi captions.
- **Map:** India and neighbours (Natural Earth 1:50m), with animated routes: Delhi → Daulatabad (~1,000 km, Muhammad bin Tughlaq), Samarkand → Delhi (Timur 1398), Isfahan → Delhi (Nadir Shah 1739), Meerut → Delhi (1857), Delhi → Rangoon (Bahadur Shah Zafar exiled), Calcutta → Delhi (capital shift 1911), Lahore → Delhi (Partition refugees).
- **Big moments on screen:** `8 CITIES`, `1206`, `SACKED`, `PEACOCK THRONE`, `KOH-I-NOOR`, `1857`, `1931`, `PARTITION` stamp, `3 CRORE+` counter, the chalk tally, final `DELHI`.
- **Camera layout:** top row of the wall runs left→right for sections 1–5, bottom row right→left for sections 6–11, map in the middle.

---

## 4. Sound

| Layer | Details |
|---|---|
| Narration | ElevenLabs voice **“Aman – Warm Hindi Storyteller”**, model `eleven_multilingual_v2`, recorded in 11 takes, split into 64 lines, natural pauses kept (speech 213 s + pauses 38 s) |
| Music | ElevenLabs Music `eleven_music_v2_5`, instrumental, 252 s: tanpura drone, sarangi and bansuri phrases, low strings, slow tabla / frame-drum pulse (~70 BPM), hushed start, swell in the middle, hopeful resolution. Ducks under the voice (side-chain), sits at about −28 LUFS under the −15 LUFS mix. File: `delhi_hi/audio/score.mp3` |
| Sound effects | 143 synthesised cues (no samples, nothing to license): 52 whooshes on camera moves, 30 pops as prints land, 18 impacts, 10 risers into each section, 8 heartbeats, 8 chalk ticks, 6 stamps, 4 booms, 4 counter ticks, 3 pencil strokes, plus quiet room tone |
| Beat hits | boom on “दिल्ली आठ बार बसी है”, on 1911 and on the final DELHI title; impacts on तैमूर, लूट, नादिर शाह, कोहिनूर, “राजधानी … दिल्ली आएगी”, बँटवारा, “सब चले गए”; heartbeats under 1857 and 1947; risers into all 10 section changes |
| Final mix | `delhi_hi/audio/mix.m4a` — two-pass loudness normalised |

---

## 5. Captions

- Hindi (Devanagari), white Noto Sans Devanagari Bold with dark outline and soft shadow, bottom centre, burned in with FFmpeg/libass (correct conjunct shaping).
- 94 caption cards in the film, long lines split at punctuation and timed to the narration.
- 32 caption cards in the reel, larger (66 px) and raised to ~430 px from the bottom so they stay clear of Instagram's buttons.
- Clean SRT files are included for YouTube's own caption track.

---

## 6. Full film — timeline and narration

### YouTube chapters

```
0:00 15 अगस्त 1947 — दिल्ली आठ बार बसी है
0:17 इन्द्रप्रस्थ — महाभारत की दिल्ली
0:40 लाल कोट और क़िला राय पिथौरा
0:59 दिल्ली सल्तनत और क़ुतुब मीनार
1:18 सीरी, तुग़लक़ाबाद, जहाँपनाह, फ़िरोज़ाबाद
1:55 तैमूर, बाबर और दीनपनाह
2:23 शाहजहानाबाद — पुरानी दिल्ली
2:47 नादिर शाह से 1857 तक
3:11 नई दिल्ली — आठवाँ शहर
3:35 1947 — आज़ादी और बँटवारा
3:51 आज की दिल्ली
```

### Narration, line by line

**1. Cold open — 15 August 1947** (0:00)

| # | Time | Narration (Hindi) |
|---|---|---|
| 1 | 0:00 | 14 अगस्त 1947। आधी रात। |
| 2 | 0:04 | दिल्ली में एक नया देश जाग रहा था। |
| 3 | 0:06 | पर ये शहर इससे पहले भी कई बार जागा था… और कई बार उजड़ा था। |
| 4 | 0:10 | कहते हैं, दिल्ली आठ बार बसी है। |
| 5 | 0:13 | हर बार नया राजा, नया क़िला, नया शहर। |

**2. Indraprastha — the legend** (0:17)

| # | Time | Narration (Hindi) |
|---|---|---|
| 6 | 0:17 | कहानी शुरू होती है महाभारत के ज़माने से। |
| 7 | 0:20 | पांडवों ने यमुना किनारे एक नगर बसाया, इन्द्रप्रस्थ। |
| 8 | 0:24 | लोग मानते हैं, वो जगह आज का पुराना क़िला है। |
| 9 | 0:27 | वहाँ खुदाई में ढाई हज़ार साल से भी पुराने बर्तन मिले हैं। |
| 10 | 0:31 | सम्राट अशोक का एक शिलालेख भी दिल्ली की ज़मीन में मिला। |
| 11 | 0:34 | और मेहरौली का लोहे का खंभा, सोलह सौ साल बाद भी ज़ंग से बचा हुआ है। |

**3. Lal Kot & Qila Rai Pithora (City 1)** (0:39)

| # | Time | Narration (Hindi) |
|---|---|---|
| 12 | 0:39 | ग्यारहवीं सदी में तोमर राजाओं ने यहाँ लाल कोट बनवाया। |
| 13 | 0:43 | इसे दिल्ली का पहला क़िलेबंद शहर माना जाता है। |
| 14 | 0:47 | फिर आए पृथ्वीराज चौहान, और लाल कोट बन गया क़िला राय पिथौरा। |
| 15 | 0:51 | पर 1192 में, तराइन की लड़ाई में पृथ्वीराज हार गए। |
| 16 | 0:55 | और दिल्ली पर एक नई ताक़त का झंडा लहराया। |

**4. Delhi Sultanate & Qutb Minar** (0:58)

| # | Time | Narration (Hindi) |
|---|---|---|
| 17 | 0:58 | 1206 में शुरू हुई दिल्ली सल्तनत। |
| 18 | 1:01 | क़ुतुबुद्दीन ऐबक ने एक मीनार की नींव रखी। |
| 19 | 1:05 | इल्तुतमिश ने उसे पूरा किया। आज हम उसे क़ुतुब मीनार कहते हैं। |
| 20 | 1:10 | क़रीब 73 मीटर ऊँची, दुनिया की सबसे ऊँची ईंटों वाली मीनार। |
| 21 | 1:14 | पर उत्तर-पश्चिम से एक ख़तरा बढ़ रहा था। मंगोल। |

**5. Siri to Firozabad (Cities 2–5)** (1:18)

| # | Time | Narration (Hindi) |
|---|---|---|
| 22 | 1:18 | मंगोलों से बचने के लिए अलाउद्दीन ख़िलजी ने बसाया, सीरी। |
| 23 | 1:22 | फिर ग़यासुद्दीन तुग़लक़ ने बनवाया एक विशाल क़िला, तुग़लक़ाबाद। |
| 24 | 1:26 | पर सूफ़ी संत निज़ामुद्दीन औलिया से उसकी ठन गई। |
| 25 | 1:30 | कहा जाता है, संत ने कहा था, "हनूज़ दिल्ली दूर अस्त", यानी दिल्ली अभी दूर है। |
| 26 | 1:36 | और सुल्तान दिल्ली पहुँचने से पहले ही मारा गया। |
| 27 | 1:39 | उसके बेटे मुहम्मद बिन तुग़लक़ ने बसाया, जहाँपनाह। |
| 28 | 1:43 | फिर वो पूरी राजधानी क़रीब एक हज़ार किलोमीटर दूर, दौलताबाद ले गया। |
| 29 | 1:47 | फ़िरोज़ शाह तुग़लक़ ने यमुना किनारे बसाया फ़िरोज़ाबाद, और वहाँ अशोक का एक स्तंभ लाकर खड़ा कर दिया। |

**6. Timur, Babur, Dinpanah (City 6)** (1:55)

| # | Time | Narration (Hindi) |
|---|---|---|
| 30 | 1:55 | 1398। समरकंद से तैमूर आया। |
| 31 | 1:59 | कुछ ही दिनों में दिल्ली लूट ली गई। |
| 32 | 2:01 | 1526 में पानीपत की जंग। बाबर जीता, और मुग़ल आए। |
| 33 | 2:06 | हुमायूँ ने दीनपनाह की नींव रखी। |
| 34 | 2:08 | पर शेरशाह सूरी ने उसे हराकर, उसी जगह अपना क़िला खड़ा किया। |
| 35 | 2:13 | हुमायूँ लौटा, पर अपनी लाइब्रेरी की सीढ़ियों से गिरकर चल बसा। |
| 36 | 2:17 | उसकी याद में बना हुमायूँ का मक़बरा, जिसे ताज महल की प्रेरणा माना जाता है। |

**7. Shahjahanabad (City 7)** (2:23)

| # | Time | Narration (Hindi) |
|---|---|---|
| 37 | 2:23 | 1639। शाहजहाँ ने आगरा छोड़कर दिल्ली में नया शहर बसाया। |
| 38 | 2:28 | शाहजहानाबाद। जिसे आज हम पुरानी दिल्ली कहते हैं। |
| 39 | 2:32 | लाल पत्थर का वो क़िला, जिसे दुनिया लाल क़िला कहती है। |
| 40 | 2:36 | सामने चाँदनी चौक, जिसके बीच से कभी एक नहर बहती थी। |
| 41 | 2:40 | और देश की सबसे बड़ी मस्जिदों में से एक, जामा मस्जिद। |
| 42 | 2:44 | पर ये रौनक़ ज़्यादा दिन नहीं टिकी। |

**8. Nadir Shah to 1857** (2:47)

| # | Time | Narration (Hindi) |
|---|---|---|
| 43 | 2:47 | 1739। ईरान से नादिर शाह आया। |
| 44 | 2:50 | वो अपने साथ ले गया तख़्त-ए-ताऊस, और कोहिनूर। |
| 45 | 2:54 | 1857। मेरठ के बाग़ी सिपाही दिल्ली पहुँचे, और बहादुर शाह ज़फ़र को अपना बादशाह मान लिया। |
| 46 | 3:01 | पर अंग्रेज़ों ने दिल्ली वापस छीन ली। |
| 47 | 3:04 | आख़िरी मुग़ल बादशाह को रंगून भेज दिया गया, और वहीं उनकी मौत हुई। |
| 48 | 3:08 | मुग़ल राज, यहीं ख़त्म हो गया। |

**9. New Delhi (City 8)** (3:10)

| # | Time | Narration (Hindi) |
|---|---|---|
| 49 | 3:10 | 1911। दिल्ली दरबार में किंग जॉर्ज पंचम ने एलान किया। |
| 50 | 3:15 | राजधानी कलकत्ता से दिल्ली आएगी। |
| 51 | 3:18 | लुटियंस और बेकर ने रायसीना की पहाड़ी पर एक नया शहर रचा। |
| 52 | 3:22 | वायसराय हाउस, जो आज राष्ट्रपति भवन है। |
| 53 | 3:25 | और पहले विश्व युद्ध के शहीद सैनिकों की याद में, इंडिया गेट। |
| 54 | 3:29 | 1931 में नई दिल्ली का उद्घाटन हुआ। दिल्ली का आठवाँ शहर। |

**10. 1947 — Partition** (3:34)

| # | Time | Narration (Hindi) |
|---|---|---|
| 55 | 3:34 | और फिर, वो आधी रात आई। |
| 56 | 3:37 | आज़ादी मिली, पर साथ में बँटवारा भी। |
| 57 | 3:39 | लाखों शरणार्थी पंजाब से दिल्ली पहुँचे। |
| 58 | 3:42 | लाजपत नगर, राजेंद्र नगर, पटेल नगर, ये कॉलोनियाँ उन्हीं के लिए बसीं। |
| 59 | 3:47 | दिल्ली ने सबको अपना लिया। जैसे हर बार किया था। |

**11. Delhi today & ending** (3:51)

| # | Time | Narration (Hindi) |
|---|---|---|
| 60 | 3:51 | 2002 में दिल्ली की पहली मेट्रो चली। |
| 61 | 3:54 | आज दिल्ली और उसके आस-पास तीन करोड़ से ज़्यादा लोग रहते हैं। |
| 62 | 3:58 | तोमर, चौहान, ख़िलजी, तुग़लक़, मुग़ल, अंग्रेज़। |
| 63 | 4:02 | सब आए, और सब चले गए। |
| 64 | 4:03 | पर दिल्ली? दिल्ली आज भी यहीं है। ज़िंदा, धड़कती हुई। |

---

## 7. Reel / Short — “दिल्ली बसी है / 8 बार”

Rendered natively at 1080×1920 from the same scene (camera pushed in 1.6× so the shots fill the tall frame), not cropped from the 16:9 film.

| Reel time | Taken from film | What you see / hear |
|---|---|---|
| 0:00–0:06 | 0:10–0:16 (lines 4–5) | Title card **दिल्ली बसी है / 8 बार** (first 3.4 s), big `8 CITIES`, boom on “दिल्ली आठ बार बसी है” |
| 0:06–0:10 | 0:40–0:44 (line 12) | City 1 · Lal Kot — walls of Lal Kot |
| 0:10–0:18 | 1:18–1:26 (lines 22–23) | City 2 · Siri, City 3 · Tughlaqabad |
| 0:18–0:22 | 1:39–1:43 (line 27) | City 4 · Jahanpanah |
| 0:22–0:29 | 1:48–1:55 (line 29) | City 5 · Firozabad, Ashoka pillar |
| 0:29–0:32 | 2:06–2:09 (line 33) | City 6 · Dinpanah |
| 0:32–0:41 | 2:23–2:32 (lines 37–38) | City 7 · Shahjahanabad, Red Fort |
| 0:41–0:46 | 3:29–3:34 (line 54) | City 8 · New Delhi, 1931 |
| 0:46–0:57 | 3:58–4:10 (lines 62–64) | Tomar… Mughal, British → tally struck → **DELHI** |

Hook in the first second: the title text plus the spoken line “दिल्ली आठ बार बसी है”. Ends on a strong payoff line, which also loops back well to the title.

---

## 8. Ready-to-post copy

### YouTube (full film)

**Title options**
1. दिल्ली 8 बार उजड़ी, 8 बार बसी — पूरी कहानी 4 मिनट में
2. दिल्ली के 8 शहर: इन्द्रप्रस्थ से नई दिल्ली तक | Delhi History in Hindi
3. वो शहर जो कभी नहीं मरा — दिल्ली का इतिहास

**Description**
```
कहते हैं, दिल्ली आठ बार बसी है।
महाभारत के इन्द्रप्रस्थ से लेकर लाल कोट, सीरी, तुग़लक़ाबाद, जहाँपनाह, फ़िरोज़ाबाद, दीनपनाह, शाहजहानाबाद और नई दिल्ली तक —
हर बार नया राजा, नया क़िला, नया शहर। तैमूर आया, नादिर शाह आया, 1857 हुआ, बँटवारा हुआ…
सब आए, और सब चले गए। पर दिल्ली आज भी यहीं है।

The story of Delhi's eight cities in 4 minutes — narrated in Hindi.

(chapters from section 6 go here)

Image credits: Wikimedia Commons contributors and the Cleveland Museum of Art (Open Access, CC0) — full list in the pinned comment / credits.
Music: ElevenLabs Music. Voice: ElevenLabs.

#दिल्ली #DelhiHistory #इतिहास #IndianHistory #Mughals #DelhiSultanate #HindiDocumentary
```
**Tags:** delhi history, delhi history in hindi, 8 cities of delhi, दिल्ली का इतिहास, seven cities of delhi, lal kot, tughlaqabad, shahjahanabad, new delhi history, mughal history hindi, indian history documentary

### Instagram Reel / YouTube Short

**Caption**
```
दिल्ली बसी है… 8 बार 🏛️
लाल कोट से नई दिल्ली तक — हर बार नया राजा, नया क़िला, नया शहर।
सब आए, और सब चले गए… पर दिल्ली आज भी यहीं है। ❤️

आप कौन-से शहर में रहते हैं? कमेंट करें 👇
पूरी कहानी YouTube पर (link in bio)

#दिल्ली #Delhi #DelhiHistory #इतिहास #IndianHistory #OldDelhi #Mughal #HistoryReels #HindiReels #DilliDiaries
```
- Cover frame: the title card at 0:01 (दिल्ली बसी है / 8 बार over `8 CITIES`).
- Audio is original (narration + score), so no licensed-music issues.

---

## 9. Image credits
| ID | What | Credit | Licence | Source |
|---|---|---|---|---|
| P01 | Nehru's 'Tryst with Destiny' speech, midnight 14-15 Aug 1947 | Unknown author | Public domain | https://commons.wikimedia.org/wiki/File:Jawaharlal_Nehru_delivering_his_%22tryst_with_destiny%22_speech.jpg |
| P02 | Purana Qila | Slyronit | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Purana_Qila,_Delhi_2.jpg |
| P03 | Iron Pillar, Qutb complex | Mark A. Wilson (College of Wooster) | Public domain | https://commons.wikimedia.org/wiki/File:Iron_Pillar,_Delhi,_May_2008.jpg |
| P04 | Walls of Lal Kot and Rai Pithora | Mychel21 | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Walls_of_Lal_Kot_and_Rai_Pithora.JPG |
| P05 | Qutb Minar | Shikhers | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Qutb_Minar_with_Neem_Tree.jpg |
| P06 | Ruins of Siri Fort wall | Nvvchar. | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Ruins_of_Siri_Fort_wall,_New_Delhi,_India_-_20090517.jpg |
| P07 | Tughlaqabad Fort | 76nitins | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Tughlaqabad_Fort_07a.JPG |
| P08 | Dargah of Nizamuddin Auliya | Zuck28 | CC0 | https://commons.wikimedia.org/wiki/File:Dargah_Hazrat_Nizamuddin_Auliya.jpg |
| P09 | Daulatabad Fort | Lakshmeesha BS | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Daulatabad_Fort_Aurangabad.jpg |
| P10 | Ashoka's pillar at Feroz Shah Kotla | Dhamijalok | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Ashoka%27s_Pillar_inside_Feroz_Shah_Kotla,_Delhi_(vertical).JPG |
| P11 | Timur distributes gifts, Zafar-nama, 1598-1600 | Shravana, Zafar-nama, 1598-1600 (Cleveland Museum of Art 2012.301) | CC0 | https://www.clevelandart.org/art/2012.301 |
| P12 | Babur after the victory over Sultan Ibrahim, 1526 (Akbar-nama) | Akbar-nama, c. 1596-1604 (Cleveland Museum of Art 2013.308) | CC0 | https://www.clevelandart.org/art/2013.308 |
| P13 | Humayun's Tomb | Naveen R Gowda | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File%3AHumayun%27s_Tomb%2C_Delhi_1.jpg |
| P14 | Lahore Gate of the Red Fort, 1858 | Dr. John Murray | Public domain | https://commons.wikimedia.org/wiki/File%3AThe_Lahore_Gate_%28Western-Gate%29_of_the_Red_Fort_in_1858.jpg |
| P15 | Chandni Chowk, Felice Beato, 1858 | Felice Beato | Public domain | https://commons.wikimedia.org/wiki/File%3AFelice_Beato_%28British%2C_born_Italy_-_View_in_the_Chanduce_Chowke_-_Google_Art_Project.jpg |
| P16 | Jama Masjid | Jakub Hałun | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File%3A20191203_Jama_Masjid%2C_Delhi_0707_6468_DxO.jpg |
| P17 | Nadir Shah, c. 1740 | Muhammad Pana | Public domain | https://commons.wikimedia.org/wiki/File%3ANadir_Shah%2C_Victoria_%26_Albert.jpg |
| P18 | Bahadur Shah Zafar | — | **not in film yet** (label card shown) | Wikimedia rate-limited the download |
| P19 | Delhi Durbar, 12 Dec 1911 | Unknown author | Public domain | https://commons.wikimedia.org/wiki/File%3ADelhi_Durbar_1911_%281%29.jpg |
| P20 | Rashtrapati Bhavan | Scott Dexter from Brooklyn, USA | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File%3ARashtrapati_Bhavan_Wide_New_Delhi_India.jpg |
| P21 | India Gate | Yann | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File%3AIndia_Gate%2C_New_Delhi.jpg |
| P22 | Refugees at Kotla camp, Aug 1947 | Photo Division, Govt. of India | Public domain | https://commons.wikimedia.org/wiki/File%3ARefugees_at_Kotla_camp.jpg |
| P23 | Delhi Metro train | Ravi Dwivedi | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File%3ADelhi_Metro_train_red_line_at_Shaheed_Sthal_metro_station.jpg |
| P24 | Panorama of Mehrauli from Lal Kot walls | Varun Shiv Kapur | CC BY 2.0 | https://commons.wikimedia.org/wiki/File%3APanoramic_view_of_Mehrauli_from_Lal_Kot_walls.jpg |


Most photos are CC BY-SA / CC BY — keep this credit list in the description or a pinned comment when publishing.

---

## 10. What is still open

- **P18 Bahadur Shah Zafar:** the photo could not be downloaded (Wikimedia kept returning “too many requests”); the film shows a red label card at 2:54–3:07 instead. Swap in the 1858 photo later and re-render.
- **Big MP4s** are not on GitHub (GitHub CLI login failed in the cloud session). Download them from the workspace or re-render.
- The 1:18 Siri photo label and some small map labels are small on phone screens; fine at 1080p.

---

## 11. How to rebuild

```bash
cd delhi_hi
S=~/.claude/skills/cinematic-film/scripts
python3 $S/prep_assets.py --project .
python3 $S/render.py --project . --size 1920x1080 --out out/film_video.mp4          # ~30 min
python3 $S/render.py --project . --cues && python3 $S/build_sfx.py --project .
python3 $S/mix_soundtrack.py --project . --music audio/score.mp3 --music-db -3 --sfx-db -2 \
    --duck-ratio 3 --duck-threshold 0.03 --music-level 0.09 --music-eq-dip 4
python3 captions/make_ass.py --out captions/hi_16x9.ass --srt captions/hindi.srt
ffmpeg -i out/film_video.mp4 -i audio/mix.m4a -map 0:v -map 1:a -vf ass=captions/hi_16x9.ass \
    -c:v libx264 -crf 22 -c:a aac -b:a 192k -shortest out/delhi_film_hindi_final_1080p.mp4
python3 reel/build_reel.py                                                          # ~10 min
```

Key files: `script.json` (Hindi script), `scene.py` (all visuals, camera and sound cues), `photos.json`, `map.json`, `audio/timing.json`, `audio/takes/` (Aman's recordings).
