# EP 3: Bihar — ढाई हज़ार साल की कहानी. Hinglish narration (north-Indian style).
# Each line: (caption text, spoken text for TTS, hero/visual note, typed label)
# Spoken text rules: every Hindi/Urdu/Sanskrit word and every Indian name in Devanagari (so the voice says it natively),
# real English words in Latin, numbers written as words, medium-expressive v4 tags used sparingly.
import json
T = {}
T["T01_cold_open"] = [
 ("सन 1193 के आसपास। Nalanda, Bihar।", "[serious] सन ग्यारह सौ तिरानवे के आसपास… नालंदा। बिहार।", "nalanda burning", "NALANDA · ~1193"),
 ("दुनिया की सबसे पुरानी universities में से एक। हज़ारों students, अनगिनत किताबें।", "दुनिया की सबसे पुरानी universities में से एक। हज़ारों students… अनगिनत किताबें।", "nalanda scholars", ""),
 ("फिर हमला हुआ। और कहते हैं, उसकी library की आग महीनों तक जलती रही।", "फिर हमला हुआ। और कहते हैं, उसकी library की आग… महीनों तक जलती रही।", "fire", "महीनों तक आग"),
 ("पर Bihar की कहानी इस आग से बहुत पुरानी है।", "[softly] पर बिहार की कहानी, इस आग से बहुत… बहुत पुरानी है।", "", ""),
 ("Buddha को ज्ञान यहीं मिला। Mahavira यहीं पैदा हुए।", "बुद्ध को ज्ञान यहीं मिला। महावीर यहीं पैदा हुए।", "bodhi tree", ""),
 ("Chanakya, Chandragupta, Ashoka, Aryabhata, Guru Gobind Singh, सबकी कहानी इसी ज़मीन से जुड़ी है।", "चाणक्य, चंद्रगुप्त, अशोक, आर्यभट, गुरु गोबिंद सिंह… सबकी कहानी इसी ज़मीन से जुड़ी है।", "name wall", ""),
 ("तो चलो, आज समझते हैं Bihar की कहानी। ढाई हज़ार साल, बिल्कुल सीधी भाषा में।", "[warmly] तो चलो, आज समझते हैं बिहार की कहानी। ढाई हज़ार साल… बिल्कुल सीधी भाषा में।", "title", "EP 3 · BIHAR"),
]
T["T02_geography"] = [
 ("पहले थोड़ी geography। Map देखो।", "पहले थोड़ी geography। Map देखो।", "India map", ""),
 ("Bihar, UP के ठीक पूरब में है। और गंगा UP से निकलकर सीधे Bihar में आती है।", "बिहार, यूपी के ठीक पूरब में है। और गंगा, यूपी से निकलकर सीधे बिहार में आती है।", "ganga flows in", ""),
 ("और Bihar को बीच से दो हिस्सों में बाँट देती है। उत्तर बिहार, दक्षिण बिहार।", "और बिहार को बीच से दो हिस्सों में बाँट देती है। उत्तर बिहार… दक्षिण बिहार।", "north/south split", ""),
 ("Area करीब 94 हज़ार square kilometre। 38 districts।", "Area करीब चौरानवे हज़ार square kilometre। अड़तीस districts।", "stats", "94,163 KM² · 38 DISTRICTS"),
 ("पर आबादी? करीब 13 करोड़। देश के top three states में।", "पर आबादी? करीब तेरह करोड़! देश के top three states में।", "population", "~13 करोड़"),
 ("ऊपर Nepal, नीचे Jharkhand, पूरब में Bengal, पश्चिम में UP।", "ऊपर नेपाल, नीचे झारखंड, पूरब में बंगाल, पश्चिम में यूपी।", "neighbours", ""),
 ("Nepal की पहाड़ियों से उतरती हैं Gandak, Bagmati और Kosi। और दक्षिण से आती है Son।", "नेपाल की पहाड़ियों से उतरती हैं गंडक, बागमती, और कोसी। और दक्षिण से आती है सोन।", "rivers draw", ""),
 ("Kosi बार-बार रास्ता बदलती है, बाढ़ लाती है। इसीलिए इसे कहते हैं, Bihar का शोक।", "कोसी बार-बार रास्ता बदलती है, बाढ़ लाती है। इसीलिए इसे कहते हैं… बिहार का शोक।", "kosi flood", "SORROW OF BIHAR"),
 ("पर यही नदियाँ ज़मीन को उपजाऊ भी बनाती हैं। धान, गेहूँ, मक्का, लीची और मखाना।", "पर यही नदियाँ ज़मीन को उपजाऊ भी बनाती हैं। धान, गेहूँ, मक्का… लीची और मखाना।", "fields", ""),
 ("और नाम? Bihar शब्द आया है विहार से। यानी बौद्ध मठ।", "[curious] और नाम? बिहार शब्द आया है विहार से। यानी, बौद्ध मठ।", "vihara", "विहार → बिहार"),
 ("कभी यहाँ इतने विहार थे, कि पूरे इलाके का नाम ही पड़ गया, Bihar।", "कभी यहाँ इतने विहार थे, कि पूरे इलाके का नाम ही पड़ गया… बिहार।", "", ""),
]
T["T03_magadh"] = [
 ("अब चलते हैं ढाई हज़ार साल पीछे।", "अब चलते हैं, ढाई हज़ार साल पीछे।", "rewind", ""),
 ("उस time गंगा के मैदान में सोलह बड़े राज्य थे। महाजनपद।", "उस time गंगा के मैदान में सोलह बड़े राज्य थे। महाजनपद।", "16 mahajanapadas", "16 महाजनपद"),
 ("और इनमें सबसे ताक़तवर निकला, Magadh। Capital थी Rajgir, पाँच पहाड़ियों से घिरा शहर।", "और इनमें सबसे ताक़तवर निकला… मगध। Capital थी राजगीर, पाँच पहाड़ियों से घिरा शहर।", "rajgir hills", "MAGADH"),
 ("और उत्तर में, Vaishali के Licchavi, राजा से नहीं, सभा से राज चलाते थे।", "और उत्तर में, वैशाली के लिच्छवी… राजा से नहीं, सभा से राज चलाते थे।", "assembly", "VAISHALI"),
 ("इसीलिए Vaishali को दुनिया के सबसे पुराने गणराज्यों में गिना जाता है।", "इसीलिए वैशाली को, दुनिया के सबसे पुराने गणराज्यों में गिना जाता है।", "", "गणराज्य"),
 ("Vaishali के पास ही पैदा हुए Mahavira, जैन धर्म के चौबीसवें तीर्थंकर।", "वैशाली के पास ही पैदा हुए महावीर। जैन धर्म के चौबीसवें तीर्थंकर।", "mahavira", "MAHAVIRA"),
 ("और Gaya के पास, एक पीपल के पेड़ के नीचे, Siddhartha को ज्ञान मिला। वो बन गए, Buddha।", "[softly] और गया के पास, एक पीपल के पेड़ के नीचे… सिद्धार्थ को ज्ञान मिला। और वो बन गए, बुद्ध।", "bodhi tree", "BODH GAYA"),
 ("वो जगह आज Bodh Gaya है, और Mahabodhi Temple एक UNESCO World Heritage Site।", "वो जगह आज बोधगया है। और महाबोधि मंदिर, एक UNESCO World Heritage Site।", "mahabodhi photo", "MAHABODHI · UNESCO"),
 ("सोचो, दो बड़े धर्म, एक ही ज़मीन पर, लगभग एक ही दौर में।", "[curious] सोचो… दो बड़े धर्म, एक ही ज़मीन पर, लगभग एक ही दौर में।", "", ""),
]
T["T04_maurya"] = [
 ("फिर Magadh की नई capital बनी, गंगा किनारे, Pataliputra। आज का Patna।", "फिर मगध की नई capital बनी, गंगा किनारे… पाटलिपुत्र। आज का पटना।", "pataliputra", "PATALIPUTRA"),
 ("करीब 321 BC में, एक गुरु ने एक नौजवान को तैयार किया। गुरु थे Chanakya, शिष्य Chandragupta Maurya।", "करीब तीन सौ इक्कीस BC में, एक गुरु ने एक नौजवान को तैयार किया। गुरु थे चाणक्य… और शिष्य, चंद्रगुप्त मौर्य।", "chanakya", "~321 BC"),
 ("दोनों ने मिलकर Nanda राज ख़त्म किया, और खड़ा किया Maurya साम्राज्य।", "दोनों ने मिलकर नंद राज ख़त्म किया, और खड़ा किया… मौर्य साम्राज्य।", "", "MAURYA EMPIRE"),
 ("Greek राजदूत Megasthenes ने लिखा, Pataliputra की लकड़ी की दीवार में 570 बुर्ज और 64 दरवाज़े हैं।", "यूनान से आए राजदूत, मेगस्थनीज़ ने लिखा, पाटलिपुत्र की लकड़ी की दीवार में पाँच सौ सत्तर बुर्ज हैं… और चौंसठ दरवाज़े।", "wooden wall", "570 बुर्ज · 64 दरवाज़े"),
 ("फिर आए Chandragupta के पोते, Ashoka।", "फिर आए चंद्रगुप्त के पोते… अशोक।", "ashoka", "ASHOKA"),
 ("Ashoka के time ये साम्राज्य Afghanistan से Bengal तक, और नीचे Karnataka तक फैल गया।", "अशोक के time, ये साम्राज्य अफ़ग़ानिस्तान से बंगाल तक… और नीचे कर्नाटक तक फैल गया।", "empire map", ""),
 ("पर Kalinga की लड़ाई में इतना खून बहा, कि Ashoka ने तलवार ही छोड़ दी।", "[serious] पर कलिंग की लड़ाई में इतना ख़ून बहा… कि अशोक ने तलवार ही छोड़ दी।", "kalinga", "KALINGA"),
 ("उसने पत्थर के खंभों पर धम्म के संदेश लिखवाए। Vaishali और Lauriya में ये खंभे आज भी खड़े हैं।", "उसने पत्थर के खंभों पर धम्म के संदेश लिखवाए। वैशाली और लौरिया में, ये खंभे आज भी खड़े हैं।", "pillar photo", "ASHOKA PILLAR"),
 ("और Ashoka के शेरों वाला चिह्न? वो आज भारत का राष्ट्रीय प्रतीक है।", "[warmly] और अशोक के शेरों वाला चिह्न? वो आज भारत का राष्ट्रीय प्रतीक है।", "lion capital", ""),
]
T["T05_knowledge"] = [
 ("Maurya के बाद, करीब 320 AD में, Pataliputra से फिर उठा एक बड़ा राज। Gupta साम्राज्य।", "मौर्य के बाद, करीब तीन सौ बीस AD में, पाटलिपुत्र से फिर उठा एक बड़ा राज… गुप्त साम्राज्य।", "gupta court", "GUPTA EMPIRE · ~320 AD"),
 ("इस दौर को कहते हैं भारत का golden age। Science, maths, कला, सब में।", "इस दौर को कहते हैं, भारत का golden age। Science, maths, कला… सब में।", "", "GOLDEN AGE"),
 ("Pataliputra के पास, Kusumapura में, 23 साल के एक नौजवान ने एक किताब लिखी। Aryabhatiya।", "पाटलिपुत्र के पास, कुसुमपुर में, तेईस साल के एक नौजवान ने एक किताब लिखी… आर्यभटीय।", "aryabhata", "ARYABHATA · 499 AD"),
 ("Aryabhata ने बताया, धरती अपनी धुरी पर घूमती है। और pi की value निकाली, लगभग 3.1416।", "आर्यभट ने बताया, धरती अपनी धुरी पर घूमती है। और pi की value निकाली… लगभग तीन दशमलव एक चार एक छह।", "earth spin", "π ≈ 3.1416"),
 ("फिर करीब पाँचवीं सदी में, Gupta राजाओं के time शुरू हुआ Nalanda महाविहार।", "फिर करीब पाँचवीं सदी में, गुप्त राजाओं के time शुरू हुआ… नालंदा महाविहार।", "nalanda photo", "NALANDA"),
 ("दूर-दूर से students आते थे। और कहते हैं, entrance इतना tough था कि ज़्यादातर gate से ही लौट जाते थे।", "चीन, कोरिया, तिब्बत… दूर-दूर से students आते थे। [chuckles] और कहते हैं, entrance इतना tough था, कि ज़्यादातर तो gate से ही लौट जाते थे!", "gate", ""),
 ("China से आए Xuanzang ने यहाँ सालों पढ़ाई की, और सब कुछ लिख कर गए।", "चीन से आए ह्वेनसांग ने यहाँ सालों पढ़ाई की… और सब कुछ लिख कर गए।", "xuanzang", "XUANZANG"),
 ("बाद में Pala राजाओं ने Bhagalpur के पास बनवाया Vikramshila। एक और बड़ा महाविहार।", "बाद में पाल राजाओं ने, भागलपुर के पास बनवाया… विक्रमशिला। एक और बड़ा महाविहार।", "vikramshila", "VIKRAMSHILA"),
 ("एक वक़्त था जब दुनिया पढ़ने के लिए Bihar आती थी।", "[warmly] एक वक़्त था, जब दुनिया पढ़ने के लिए बिहार आती थी।", "", ""),
]
T["T06_sher_shah"] = [
 ("फिर बारहवीं सदी के आख़िर में, Bakhtiyar Khalji की फ़ौज आई।", "[serious] फिर बारहवीं सदी के आख़िर में, बख़्तियार ख़िलजी की फ़ौज आई।", "raid", "BAKHTIYAR KHALJI"),
 ("Nalanda और Vikramshila, दोनों तबाह हो गए। और Bihar, Delhi के sultans के हाथ में चला गया।", "नालंदा और विक्रमशिला, दोनों तबाह हो गए। और बिहार, दिल्ली के सुल्तानों के हाथ में चला गया।", "ruins", ""),
 ("फिर Sasaram से एक अफ़ग़ान नौजवान उठा। नाम था Farid। दुनिया उसे जानती है, Sher Shah Suri के नाम से।", "फिर सासाराम से एक अफ़ग़ान नौजवान उठा। नाम था फ़रीद… दुनिया उसे जानती है, शेरशाह सूरी के नाम से।", "sher shah", "SHER SHAH SURI"),
 ("कहते हैं, उसने अकेले एक शेर मार दिया था, इसीलिए नाम पड़ा Sher Khan।", "[chuckles] कहते हैं, उसने अकेले एक शेर मार दिया था… इसीलिए नाम पड़ा, शेर ख़ान।", "tiger", ""),
 ("1539 में Chausa में, और फिर Kannauj में, उसने Mughal बादशाह Humayun को हराकर भगा दिया।", "पंद्रह सौ उनतालीस में चौसा में, और फिर कन्नौज में… उसने मुग़ल बादशाह हुमायूँ को हराकर भगा दिया।", "battle", "CHAUSA · 1539"),
 ("सिर्फ़ पाँच साल राज किया, पर दिया चाँदी का rupiya, और Grand Trunk Road को फिर से बनवाया।", "सिर्फ़ पाँच साल राज किया… पर दिया चाँदी का रुपया। और ग्रैंड ट्रंक रोड को फिर से बनवाया।", "coin + road", "RUPIYA · GT ROAD"),
 ("आज जो रुपया आपकी जेब में है ना, उसका नाम वहीं से चला।", "[warmly] आज जो रुपया आपकी जेब में है ना… उसका नाम वहीं से चला।", "", ""),
 ("और उसका मक़बरा, Sasaram में, एक झील के बीचों-बीच खड़ा है।", "और उसका मक़बरा, सासाराम में, एक झील के बीचों-बीच खड़ा है।", "tomb photo", "SASARAM"),
 ("Sher Shah ने ही Patna को फिर से बसाया, गंगा किनारे एक क़िले के साथ।", "शेरशाह ने ही पटना को फिर से बसाया, गंगा किनारे एक क़िले के साथ।", "patna", "PATNA · 1541"),
 ("और 1666 में, इसी Patna में पैदा हुए सिखों के दसवें गुरु, Guru Gobind Singh जी।", "और सोलह सौ छियासठ में, इसी पटना में पैदा हुए… सिखों के दसवें गुरु, गुरु गोबिंद सिंह जी।", "patna sahib", "1666"),
 ("आज वहाँ है Takht Sri Patna Sahib, सिखों के पाँच तख़्तों में से एक।", "आज वहाँ है तख़्त श्री पटना साहिब। सिखों के पाँच तख़्तों में से एक।", "gurdwara", "TAKHT SRI PATNA SAHIB"),
]
T["T07_company_1857"] = [
 ("1764, Buxar। एक तरफ़ East India Company, दूसरी तरफ़ Mir Qasim, Awadh के Nawab और Mughal बादशाह।", "सत्रह सौ चौंसठ, बक्सर। एक तरफ़ East India Company… दूसरी तरफ़ मीर क़ासिम, अवध के नवाब, और मुग़ल बादशाह।", "buxar battle", "BUXAR · 1764"),
 ("Company जीत गई। और Bengal, Bihar, Orissa का पूरा लगान अंग्रेज़ों के हाथ आ गया।", "Company जीत गई। और बंगाल, बिहार, उड़ीसा का पूरा लगान… अंग्रेज़ों के हाथ आ गया।", "", "DIWANI · 1765"),
 ("1770 में भयंकर अकाल पड़ा। Bengal और Bihar में लाखों लोग मरे।", "[softly] सत्रह सौ सत्तर में भयंकर अकाल पड़ा। बंगाल और बिहार में, लाखों लोग मरे।", "famine", "1770"),
 ("उसके बाद अंग्रेज़ों ने Patna में बनवाया अनाज का एक विशाल गोदाम, Golghar।", "उसके बाद अंग्रेज़ों ने पटना में बनवाया, अनाज का एक विशाल गोदाम… गोलघर।", "golghar photo", "GOLGHAR · 1786"),
 ("पर कहते हैं, ये कभी पूरा भरा ही नहीं गया!", "[chuckles] पर कहते हैं, ये कभी पूरा भरा ही नहीं गया!", "", ""),
 ("फिर आया 1857। और Bihar में बग़ावत का चेहरा बने, 80 साल के Babu Veer Kunwar Singh।", "फिर आया अठारह सौ सत्तावन। और बिहार में बग़ावत का चेहरा बने… अस्सी साल के, बाबू वीर कुँवर सिंह।", "kunwar singh", "VEER KUNWAR SINGH"),
 ("Jagdishpur के इस ज़मींदार ने महीनों तक अंग्रेज़ों को छकाया।", "जगदीशपुर के इस ज़मींदार ने, महीनों तक अंग्रेज़ों को छकाया।", "", "JAGDISHPUR"),
 ("कहते हैं, गंगा पार करते वक़्त हाथ में गोली लगी, तो उन्होंने अपना हाथ ख़ुद काटकर गंगा को अर्पण कर दिया।", "[serious] कहते हैं, गंगा पार करते वक़्त हाथ में गोली लगी… तो उन्होंने अपना हाथ ख़ुद काटकर, गंगा को अर्पण कर दिया।", "ganga crossing", ""),
 ("आख़िरी लड़ाई जीती, Jagdishpur पर फिर से अपना झंडा फहराया, और कुछ ही दिन बाद दुनिया छोड़ दी।", "आख़िरी लड़ाई जीती, जगदीशपुर पर फिर से अपना झंडा फहराया… और कुछ ही दिन बाद, दुनिया छोड़ दी।", "", "1858"),
]
T["T08_bihar_formed"] = [
 ("अब तक Bihar, Bengal Presidency का बस एक हिस्सा था।", "अब तक बिहार, बंगाल प्रेसिडेंसी का बस एक हिस्सा था।", "bengal presidency map", ""),
 ("फिर 22 March 1912 को अलग province बना, Bihar और Orissa। तभी से ये दिन मनाया जाता है, Bihar Diwas।", "फिर बाईस मार्च, उन्नीस सौ बारह को, अलग province बना… बिहार और उड़ीसा। तभी से ये दिन मनाया जाता है, बिहार दिवस।", "map split", "22 MARCH 1912"),
 ("और 1936 में Orissa भी अलग हो गया।", "और उन्नीस सौ छत्तीस में, उड़ीसा भी अलग हो गया।", "", "1936"),
 ("1917 में Champaran के एक किसान, Rajkumar Shukla, Gandhi जी के पीछे ही पड़ गए।", "[chuckles] उन्नीस सौ सत्रह में, चंपारण के एक किसान, राजकुमार शुक्ल… गांधी जी के पीछे ही पड़ गए।", "farmer", "CHAMPARAN · 1917"),
 ("बोले, चलिए, ख़ुद देखिए, अंग्रेज़ हमसे ज़बरदस्ती नील की खेती करवाते हैं।", "बोले, चलिए, ख़ुद देखिए… अंग्रेज़ हमसे ज़बरदस्ती नील की खेती करवाते हैं।", "indigo", "नील"),
 ("Gandhi जी आए। और Champaran बना भारत में उनका पहला सत्याग्रह।", "गांधी जी आए। और चंपारण बना, भारत में उनका पहला सत्याग्रह।", "satyagraha", "पहला सत्याग्रह"),
 ("अंग्रेज़ों को झुकना पड़ा। और यहीं से Gandhi जी पूरे देश के नेता बन गए।", "अंग्रेज़ों को झुकना पड़ा। और यहीं से गांधी जी, पूरे देश के नेता बन गए।", "", ""),
 ("और इसी Bihar के Ziradei गाँव से थे Dr. Rajendra Prasad, आज़ाद भारत के पहले राष्ट्रपति।", "और इसी बिहार के ज़ीरादेई गाँव से थे, डॉक्टर राजेंद्र प्रसाद। आज़ाद भारत के पहले राष्ट्रपति।", "", "FIRST PRESIDENT"),
]
T["T09_today"] = [
 ("आज़ादी के बाद, 1974 में, Patna के Gandhi Maidan से एक आवाज़ उठी।", "आज़ादी के बाद, उन्नीस सौ चौहत्तर में… पटना के गांधी मैदान से एक आवाज़ उठी।", "rally", "GANDHI MAIDAN · 1974"),
 ("Jayaprakash Narayan, यानी JP ने नारा दिया, सम्पूर्ण क्रांति।", "जयप्रकाश नारायण, यानी JP… ने नारा दिया, सम्पूर्ण क्रांति!", "", "सम्पूर्ण क्रांति"),
 ("ये आंदोलन पूरे देश में फैला, और Delhi की सरकार तक हिल गई।", "ये आंदोलन पूरे देश में फैला, और दिल्ली की सरकार तक हिल गई।", "", ""),
 ("फिर 15 November 2000 को, Bihar का दक्षिणी हिस्सा अलग हुआ, और बना नया state, Jharkhand।", "फिर पंद्रह नवंबर, दो हज़ार को, बिहार का दक्षिणी हिस्सा अलग हुआ… और बना नया state, झारखंड।", "map split", "JHARKHAND · 2000"),
 ("कोयला, लोहा, खदानें, ज़्यादातर Jharkhand में चली गईं। Bihar के पास बचीं, नदियाँ, खेत और लोग।", "[serious] कोयला, लोहा, खदानें… ज़्यादातर झारखंड में चली गईं। बिहार के पास बचीं, नदियाँ, खेत… और लोग।", "", ""),
 ("और यही लोग Bihar की सबसे बड़ी ताक़त हैं। देश के सबसे जवान states में से एक।", "और यही लोग, बिहार की सबसे बड़ी ताक़त हैं। देश के सबसे जवान states में से एक।", "youth", ""),
 ("Civil services की तैयारी हो या कोई भी बड़ा शहर, Bihar के लोग हर जगह मिलेंगे।", "[warmly] Civil services की तैयारी हो, या कोई भी बड़ा शहर… बिहार के लोग, हर जगह मिलेंगे।", "students", ""),
 ("और Chhath Puja? अब Delhi से Dubai और New York तक मनाई जाती है।", "और छठ पूजा? अब दिल्ली से दुबई, और New York तक मनाई जाती है।", "chhath", "CHHATH"),
]
T["T10_cities"] = [
 ("अब असली मज़ा। Bihar के शहर, और उनकी पहचान।", "[excited] अब असली मज़ा! बिहार के शहर… और उनकी पहचान।", "", ""),
 ("Patna, capital। Golghar, Gandhi Maidan, और Patna Sahib।", "पटना, capital। गोलघर, गांधी मैदान, और पटना साहिब।", "", "PATNA"),
 ("Gaya, जहाँ लोग पूर्वजों के लिए पिंडदान करने आते हैं। और पास में, Bodh Gaya।", "गया, जहाँ लोग अपने पूर्वजों के लिए पिंडदान करने आते हैं। और पास में, बोधगया।", "", "GAYA"),
 ("Rajgir, गर्म पानी के कुंड, और पहाड़ी पर विश्व शांति स्तूप।", "राजगीर। गर्म पानी के कुंड, और पहाड़ी पर विश्व शांति स्तूप।", "", "RAJGIR"),
 ("Nalanda, जहाँ पुराने खंडहरों के पास फिर से नई Nalanda University खड़ी है।", "नालंदा, जहाँ पुराने खंडहरों के पास… फिर से नई नालंदा यूनिवर्सिटी खड़ी है।", "", "NALANDA"),
 ("Bhagalpur, silk city। यहाँ का tussar silk दूर-दूर तक जाता है।", "भागलपुर, silk city। यहाँ का तसर सिल्क, दूर-दूर तक जाता है।", "", "BHAGALPUR"),
 ("Muzaffarpur की शाही लीची। इतनी famous, कि उसे GI tag मिला है।", "मुज़फ़्फ़रपुर की शाही लीची। इतनी famous, कि उसे GI tag मिला है।", "", "MUZAFFARPUR"),
 ("Madhubani और Darbhanga, मिथिला की धरती। Madhubani painting और मखाना।", "मधुबनी और दरभंगा, मिथिला की धरती। मधुबनी painting… और मखाना।", "", "MITHILA"),
 ("भारत का ज़्यादातर मखाना, Bihar में ही उगता है।", "भारत का ज़्यादातर मखाना, बिहार में ही उगता है।", "", ""),
 ("Sitamarhi, जहाँ माना जाता है, माता Sita का जन्म हुआ।", "सीतामढ़ी, जहाँ माना जाता है, माता सीता का जन्म हुआ।", "", "SITAMARHI"),
 ("Sasaram, Sher Shah का मक़बरा। Munger, योग का school।", "सासाराम, शेरशाह का मक़बरा। मुंगेर, योग का school।", "", "SASARAM · MUNGER"),
 ("Hajipur के केले, और Sonepur का मेला, जिसे एशिया के सबसे बड़े पशु मेलों में गिना जाता है।", "हाजीपुर के केले… और सोनपुर का मेला, जिसे एशिया के सबसे बड़े पशु मेलों में गिना जाता है।", "", "HAJIPUR · SONEPUR"),
 ("और खाने में? लिट्टी-चोखा, सत्तू, Gaya का तिलकुट, Silao का खाजा।", "[laughs] और खाने में? लिट्टी-चोखा, सत्तू, गया का तिलकुट… और सिलाव का खाजा!", "", ""),
 ("एक बार लिट्टी-चोखा खा लिया ना, तो pizza भूल जाओगे।", "[chuckles] एक बार लिट्टी-चोखा खा लिया ना… तो pizza भूल जाओगे।", "", ""),
]
T["T11_end"] = [
 ("तो ये है Bihar। जहाँ दुनिया को Buddha का ज्ञान मिला, गणराज्य मिला, और एक विशाल साम्राज्य मिला।", "[warmly] तो ये है बिहार। जहाँ दुनिया को बुद्ध का ज्ञान मिला, गणराज्य मिला, और एक विशाल साम्राज्य मिला।", "", ""),
 ("राज बदले, राजधानियाँ बदलीं, border बदले।", "राज बदले, राजधानियाँ बदलीं, border बदले।", "", ""),
 ("पर Nalanda की तरह, Bihar हर बार फिर से उठ खड़ा होता है।", "[softly] पर नालंदा की तरह… बिहार हर बार, फिर से उठ खड़ा होता है।", "", ""),
 ("और गंगा? वो यहाँ से आगे, Bengal की ओर बहती रहती है।", "और गंगा? वो यहाँ से आगे… बंगाल की ओर बहती रहती है।", "", ""),
 ("अगले episode में किस state की कहानी सुनना चाहोगे? Comment में बताओ।", "अगले episode में, किस state की कहानी सुनना चाहोगे? Comment में बताओ!", "", ""),
 ("जितना जाना, उतना अनजाना। Subscribe करो, XSifar।", "[warmly] जितना जाना… उतना अनजाना। Subscribe करो, एक्स-सिफ़र।", "", "XSIFAR"),
]

FACTS = [
 "Nalanda Mahavihara: founded 5th c. CE under the Guptas (Kumaragupta I); destroyed c. 1193-1200 by Bakhtiyar Khalji's forces (traditional attribution). The library burning 'for months' is a tradition, hence 'कहते हैं'. UNESCO site 2016. New Nalanda University campus near Rajgir inaugurated 2024.",
 "Bihar: area 94,163 km2, 38 districts; population ~13 crore (2025 projections), 2nd/3rd most populous state, so 'top three' is safe. Borders Nepal, UP, Jharkhand, West Bengal.",
 "Rivers: Ganga west-east; Gandak, Bagmati, Kosi from Nepal; Son from the south. Kosi called 'Sorrow of Bihar'. Bihar grows most of India's makhana (~85-90%). Name Bihar from 'vihara'.",
 "Mahajanapadas (16) c. 6th c. BCE; Magadha capital Rajagriha/Rajgir ringed by five hills. Vajji/Licchavi confederacy at Vaishali, often cited among the earliest republics ('गिना जाता है').",
 "Mahavira born at Kundagrama near Vaishali (Jain tradition), 24th tirthankara. Siddhartha's enlightenment at Bodh Gaya under a pipal (Bodhi) tree; Mahabodhi Temple UNESCO 2002.",
 "Pataliputra (Patna) became Magadha's capital (Udayin, 5th c. BCE). Chandragupta Maurya with Chanakya overthrew the Nandas c. 321 BCE. Megasthenes (via Arrian): wooden wall with 570 towers and 64 gates. Ashoka (grandson); empire from Afghanistan to Bengal and south into Karnataka; Kalinga war c. 261 BCE. Pillars at Vaishali (Kolhua) and Lauriya Nandangarh. Lion Capital (Sarnath) is India's national emblem.",
 "Gupta empire from c. 320 CE (Chandragupta I). Aryabhata wrote Aryabhatiya in 499 CE at age 23, at Kusumapura; axial rotation of Earth; pi ~3.1416. Xuanzang studied at Nalanda in the 7th c.; accounts say most applicants failed the gatekeepers' questions. Vikramashila founded by Pala king Dharmapala (c. 800) near Bhagalpur.",
 "Sher Shah Suri (born Farid Khan), father's jagir at Sasaram; 'killed a tiger' origin of the title Sher Khan is tradition. Defeated Humayun at Chausa (1539) and Kannauj/Bilgram (1540). Ruled 1540-45: silver rupiya, rebuilt the Grand Trunk Road, refounded Patna (1541). Tomb in a tank at Sasaram.",
 "Guru Gobind Singh born in Patna, 1666; Takht Sri Harmandir Ji Patna Sahib, one of the five Takhts.",
 "Battle of Buxar 22 Oct 1764: Company vs Mir Qasim, Shuja-ud-Daula (Awadh) and Shah Alam II. Diwani of Bengal, Bihar, Orissa granted 1765. Great Bengal famine 1770. Golghar granary built 1786 (Capt. John Garstin); 'never filled' is popular tradition.",
 "1857: Kunwar Singh of Jagdishpur, ~80 years old. Tradition says he cut off his wounded arm and offered it to the Ganga. Retook Jagdishpur 23 April 1858, died 26 April 1858.",
 "Bihar and Orissa Province created 22 March 1912 (Bihar Diwas). Orissa separated 1 April 1936. Champaran Satyagraha 1917, invited by Rajkumar Shukla, against indigo (tinkathia) - Gandhi's first satyagraha in India. Dr Rajendra Prasad from Ziradei (Siwan), first President.",
 "JP's 'Sampoorna Kranti' call at Gandhi Maidan, Patna, 5 June 1974. Jharkhand formed 15 Nov 2000 with most mineral areas. Bihar has the youngest population (lowest median age) among large states.",
 "City notes: Gaya pind daan; Rajgir hot springs and Vishwa Shanti Stupa; Bhagalpur tussar silk; Shahi Litchi of Muzaffarpur GI tag (2018); Mithila/Madhubani painting; Sitamarhi traditional birthplace of Sita (Punaura Dham); Munger Bihar School of Yoga; Hajipur bananas; Sonepur fair, often called among Asia's largest cattle fairs; Gaya tilkut; Silao khaja.",
]

takes, lid = [], 0
for name, lines in T.items():
    L = []
    for text, spoken, hero, typed in lines:
        lid += 1
        L.append({"id": lid, "text": text, "spoken": spoken, "hero": hero, "typed": typed})
    takes.append({"take": name, "lines": L})
json.dump({"title": "Bihar — ढाई हज़ार साल की कहानी (EP 3)", "takes": takes, "fact_notes": FACTS,
           "voice": {"voice_id": "CN3wrf4wja2qO5yPhs0E", "model": "eleven_v4", "name": "Viraj"}},
          open("script.json", "w"), ensure_ascii=False, indent=1)
for t in takes:
    print(t["take"], len(t["lines"]), len("\n\n".join(l["spoken"] for l in t["lines"])))
print("lines", lid)
