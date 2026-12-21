# Episode 2: Uttar Pradesh — 1000 saal ki kahani. Hinglish narration (north-Delhi style), Devanagari + English words.
# Each line: (text shown in captions, spoken or None if same, hero, typed label)
import json
T = {}
T["T01_cold_open"] = [
 ("2025, Prayagraj. Maha Kumbh.", "दो हज़ार पच्चीस, Prayagraj. Maha Kumbh.", "sangam crowd photo", "MAHA KUMBH 2025"),
 ("सरकारी आँकड़ों के हिसाब से, 45 दिन में करीब 66 करोड़ लोग आए।", "सरकारी आँकड़ों के हिसाब से, पैंतालीस दिन में करीब छियासठ करोड़ लोग आए।", "66 crore counter", "66 CRORE"),
 ("66 करोड़, यार! ये तो America की आबादी का लगभग दोगुना है।", "छियासठ करोड़, यार! ये तो America की आबादी का लगभग दोगुना है।", "3D bars: Kumbh vs USA", ""),
 ("और ये सब हुआ एक ही state में। Uttar Pradesh.", None, "UP map rises in 3D", "UTTAR PRADESH"),
 ("अगर UP एक अलग देश होता, तो आबादी में दुनिया के top six में आता।", "अगर UP एक अलग देश होता, तो आबादी में दुनिया के top six में आता।", "3D population bars", "24 CRORE"),
 ("करीब 24 करोड़ लोग। Brazil से भी ज़्यादा।", "करीब चौबीस करोड़ लोग। Brazil से भी ज़्यादा।", "bars", ""),
 ("तो चलो, आज समझते हैं, UP बना कैसे। पिछले एक हज़ार साल की कहानी, बिल्कुल सीधी भाषा में।", None, "title EP 2", "EP 2 · UTTAR PRADESH"),
]
T["T02_geography"] = [
 ("पहले थोड़ी geography. Map देखो।", None, "UP 3D map", ""),
 ("UP का area है करीब 2 लाख 41 हज़ार square kilometre। India का चौथा सबसे बड़ा state।", "UP का area है करीब दो लाख इकतालीस हज़ार square kilometre। India का चौथा सबसे बड़ा state।", "area number", "2,40,928 KM²"),
 ("75 districts, 18 divisions।", "पचहत्तर districts, अठारह divisions।", "district grid", "75 DISTRICTS"),
 ("ऊपर Nepal का border और Himalaya की तराई।", None, "north edge, Nepal", "NEPAL · TERAI"),
 ("नीचे Bundelkhand का पथरीला पठार।", None, "south, Bundelkhand raised plateau", "BUNDELKHAND"),
 ("और बीच में? दुनिया की सबसे उपजाऊ ज़मीनों में से एक। गंगा-यमुना का दोआब।", None, "doab glows", "GANGA-YAMUNA DOAB"),
 ("गंगा, यमुना, घाघरा, गोमती, सरयू, सब नदियाँ यहीं से होकर बहती हैं।", None, "rivers draw on, glowing", ""),
 ("और Prayagraj में गंगा और यमुना मिलती हैं। संगम।", None, "sangam point", "SANGAM"),
 ("इसीलिए UP देश में सबसे ज़्यादा गेहूँ और गन्ना उगाता है।", None, "wheat & sugarcane icons", "NO. 1 · WHEAT · SUGARCANE"),
 ("और UP के पड़ोस में? Delhi और आठ states, ऊपर से Nepal।", None, "neighbours light up", "8 STATES + DELHI + NEPAL"),
 ("अंदर भी अलग-अलग इलाके हैं। पश्चिमी UP, Braj, Rohilkhand, Awadh, Purvanchal, Bundelkhand।", None, "region names", ""),
 ("हर इलाके की बोली अलग, खाना अलग, अंदाज़ अलग।", None, "", ""),
]
T["T03_kannauj"] = [
 ("अब चलते हैं एक हज़ार साल पीछे। सन 1000 के आसपास।", "अब चलते हैं एक हज़ार साल पीछे। सन एक हज़ार के आसपास।", "timeline 1000", "1000 AD"),
 ("उस time North India का सबसे बड़ा prize था, Kannauj।", None, "Kannauj pin", "KANNAUJ"),
 ("सदियों तक तीन बड़ी ताक़तें Kannauj के लिए लड़ती रहीं। History की books इसे कहती हैं, triangular struggle।", None, "3 arrows converge", "TRIANGULAR STRUGGLE"),
 ("फिर 1018 में Ghazni से आया Mahmud।", "फिर एक हज़ार अठारह में Ghazni से आया Mahmud।", "route Ghazni → Mathura", "MAHMUD OF GHAZNI · 1018"),
 ("Mathura लूटा, Kannauj लूटा, और खज़ाना लेकर वापस चला गया।", None, "route", "LOOTED"),
 ("उसके बाद Gahadavala राजाओं ने Kannauj और Varanasi को फिर से संभाला।", None, "Varanasi pin", "GAHADAVALAS"),
 ("पर 1194 में, Chandawar की लड़ाई में, Muhammad Ghori ने राजा Jaichand को हरा दिया।", "पर ग्यारह सौ चौरानवे में, Chandawar की लड़ाई में, Muhammad Ghori ने राजा Jaichand को हरा दिया।", "battle marker", "CHANDAWAR · 1194"),
 ("और यहाँ से, ये पूरा इलाका Delhi के sultans के हाथ में चला गया।", None, "Delhi → UP arrow", ""),
]
T["T04_sultanate"] = [
 ("अगले दो सौ साल UP, Delhi Sultanate का हिस्सा रहा।", None, "", "DELHI SULTANATE"),
 ("पर 1394 में Jaunpur में एक अलग सल्तनत खड़ी हो गई। Sharqi Sultanate।", "पर तेरह सौ चौरानवे में Jaunpur में एक अलग सल्तनत खड़ी हो गई। Sharqi Sultanate।", "Jaunpur pin", "JAUNPUR · 1394"),
 ("Jaunpur इतना शानदार बना कि उसे कहा गया, Shiraz-e-Hind।", None, "Atala Masjid photo", "SHIRAZ-E-HIND"),
 ("वहाँ की Atala Masjid आज भी खड़ी है, 1408 से।", "वहाँ की Atala Masjid आज भी खड़ी है, चौदह सौ आठ से।", "photo", "ATALA MASJID · 1408"),
 ("इसी दौर में Varanasi में एक जुलाहा, दोहे लिख रहा था। Kabir।", None, "Kabir painting", "KABIR"),
 ("Kabir ने कहा, पोथी पढ़ि पढ़ि जग मुआ, पंडित भया न कोय।", None, "quote card", ""),
 ("सीधी बात, no filter। बिल्कुल UP वाला style।", None, "", ""),
]
T["T05_mughals"] = [
 ("1526, Panipat। Babur जीता, और Mughal आ गए।", "पंद्रह सौ छब्बीस, Panipat। Babur जीता, और Mughal आ गए।", "Babur painting", "1526 · MUGHALS"),
 ("और Mughals का असली power centre बना, Agra।", None, "Agra pin", "AGRA"),
 ("Akbar ने Agra में लाल पत्थर का क़िला बनवाया।", None, "Agra Fort photo", "AGRA FORT"),
 ("फिर Agra के पास एक पूरा नया शहर बसा दिया, Fatehpur Sikri।", None, "Fatehpur Sikri photo", "FATEHPUR SIKRI"),
 ("और Prayag में गंगा-यमुना के संगम पर एक क़िला बनवाया, और शहर का नाम पड़ा Ilahabad।", None, "Allahabad fort", "ILAHABAD · 1583"),
 ("उसी दौर में, 1574 में, Tulsidas ने Ramcharitmanas लिखनी शुरू की। Awadhi में, आम लोगों की भाषा में।", "उसी दौर में, पंद्रह सौ चौहत्तर में, Tulsidas ने Ramcharitmanas लिखनी शुरू की। Awadhi में, आम लोगों की भाषा में।", "manuscript", "RAMCHARITMANAS"),
 ("आज भी उत्तर भारत के लाखों घरों में वही चौपाइयाँ गाई जाती हैं।", None, "", ""),
 ("फिर आए Shah Jahan। उनकी बेगम Mumtaz Mahal की मौत 1631 में हुई।", "फिर आए Shah Jahan। उनकी बेगम Mumtaz Mahal की मौत सोलह सौ इकतीस में हुई।", "Shah Jahan painting", ""),
 ("और उनकी याद में Yamuna किनारे बना, Taj Mahal।", None, "Taj Mahal photo, 3D reveal", "TAJ MAHAL"),
 ("करीब बीस साल लगे। आज दुनिया इसे सात अजूबों में गिनती है।", None, "", "NEW 7 WONDERS"),
 ("पर Aurangzeb के बाद Mughal कमज़ोर हुए, और UP में नई ताक़तें उठीं।", None, "", ""),
]
T["T06_awadh"] = [
 ("1722 में Saadat Khan को Awadh का governor बनाया गया।", "सत्रह सौ बाईस में Saadat Khan को Awadh का governor बनाया गया।", "Awadh region glows", "AWADH · 1722"),
 ("धीरे-धीरे Awadh के Nawab, लगभग आज़ाद हो गए।", None, "", "NAWABS OF AWADH"),
 ("पहले capital थी Faizabad। फिर 1775 में Nawab Asaf-ud-Daula, capital ले आए Lucknow।", "पहले capital थी Faizabad। फिर सत्रह सौ पचहत्तर में Nawab Asaf-ud-Daula, capital ले आए Lucknow।", "route Faizabad → Lucknow", "LUCKNOW · 1775"),
 ("1784 में भयंकर अकाल पड़ा। Nawab ने काम देने के लिए बनवाया, Bara Imambara।", "सत्रह सौ चौरासी में भयंकर अकाल पड़ा। Nawab ने काम देने के लिए बनवाया, Bara Imambara।", "Bara Imambara photo", "BARA IMAMBARA · 1784"),
 ("कहते हैं, दिन में लोग बनाते थे, और रात में दूसरे लोग उसे तोड़ते थे, ताकि काम चलता रहे।", None, "", ""),
 ("तभी से कहावत बनी, जिसको न दे मौला, उसको दे Asaf-ud-Daula।", None, "quote card", ""),
 ("Lucknow की पहचान बनी तहज़ीब। पहले आप, पहले आप।", None, "Lucknow card", "TEHZEEB"),
 ("कबाब, chikankari, kathak, thumri। सब इसी दरबार में फले-फूले।", None, "colour icons", ""),
 ("पर 1856 में British ने Awadh पर कब्ज़ा कर लिया, और आख़िरी Nawab Wajid Ali Shah को Calcutta भेज दिया।", "पर अठारह सौ छप्पन में British ने Awadh पर कब्ज़ा कर लिया, और आख़िरी Nawab Wajid Ali Shah को Calcutta भेज दिया।", "Wajid Ali Shah", "1856 · ANNEXED"),
 ("और ठीक एक साल बाद, सब फट पड़ा।", None, "", ""),
]
T["T07_1857"] = [
 ("10 May 1857। Meerut।", "दस May, अठारह सौ सत्तावन। Meerut।", "Meerut pin, flash", "MEERUT · 10 MAY 1857"),
 ("सिपाहियों ने बगावत कर दी। और आग पूरे UP में फैल गई।", None, "fire spreads across map", "1857"),
 ("वैसे, Mangal Pandey भी UP के ही थे। Ballia के।", None, "Ballia pin", "MANGAL PANDEY · BALLIA"),
 ("Kanpur में Nana Sahib ने मोर्चा संभाला।", None, "Kanpur pin", "KANPUR"),
 ("Lucknow में Begum Hazrat Mahal ने अंग्रेज़ों को महीनों घेर कर रखा।", None, "Residency photo", "LUCKNOW SIEGE"),
 ("और Jhansi में? Rani Lakshmibai। ख़ूब लड़ी मर्दानी, वो तो झाँसी वाली रानी थी।", None, "Jhansi pin", "JHANSI"),
 ("बगावत दबा दी गई। पर अब India सीधे British Crown के हाथ में था।", None, "", "BRITISH CROWN · 1858"),
]
T["T08_british"] = [
 ("British ने इलाकों को जोड़ा, और 1902 में नाम रखा, United Provinces of Agra and Oudh।", "British ने इलाकों को जोड़ा, और उन्नीस सौ दो में नाम रखा, United Provinces of Agra and Oudh।", "map label", "UNITED PROVINCES · 1902"),
 ("short में, U.P.। नाम आज तक वही चल रहा है।", None, "", "U.P."),
 ("Kanpur में mills लगीं, इतनी कि उसे Manchester of the East कहा जाने लगा।", None, "Kanpur factory", "MANCHESTER OF THE EAST"),
 ("Allahabad बना politics का centre। Nehru family का घर, Anand Bhawan, यहीं था।", None, "Anand Bhawan", "ANAND BHAWAN"),
 ("1922 में Gorakhpur के Chauri Chaura में हिंसा हुई, और Gandhi जी ने पूरा Non-Cooperation movement रोक दिया।", "उन्नीस सौ बाईस में Gorakhpur के Chauri Chaura में हिंसा हुई, और Gandhi जी ने पूरा Non-Cooperation movement रोक दिया।", "Chauri Chaura pin", "CHAURI CHAURA · 1922"),
 ("1925 में Kakori के पास, Bismil और Ashfaqulla ने British खज़ाने वाली train रोक ली।", "उन्नीस सौ पच्चीस में Kakori के पास, Bismil और Ashfaqulla ने British खज़ाने वाली train रोक ली।", "train", "KAKORI · 1925"),
 ("और 1931 में, Allahabad के Alfred Park में, Chandrashekhar Azad आख़िरी दम तक लड़े।", "और उन्नीस सौ इकतीस में, Allahabad के Alfred Park में, Chandrashekhar Azad आख़िरी दम तक लड़े।", "Azad", "AZAD · 1931"),
]
T["T09_independence"] = [
 ("1947 में आज़ादी मिली।", "उन्नीस सौ सैंतालीस में आज़ादी मिली।", "", "1947"),
 ("और 24 January 1950 को United Provinces का नया नाम हुआ, Uttar Pradesh।", "और चौबीस January, उन्नीस सौ पचास को United Provinces का नया नाम हुआ, Uttar Pradesh।", "name morph", "UTTAR PRADESH · 1950"),
 ("मज़े की बात देखो, short form वही रहा। U.P.!", None, "", "U.P. = U.P."),
 ("Capital बनी Lucknow, और पहले Chief Minister बने Govind Ballabh Pant।", None, "", "LUCKNOW · G.B. PANT"),
 ("और Delhi की गद्दी का रास्ता? वो UP से होकर जाता है।", None, "", ""),
 ("अब तक नौ Prime Ministers, UP की seats से जीतकर Parliament पहुँचे हैं।", None, "9 pillars rise", "9 PMs"),
 ("फिर साल 2000 में, पहाड़ी इलाका अलग हुआ, और बना नया state, Uttarakhand।", "फिर साल दो हज़ार में, पहाड़ी इलाका अलग हुआ, और बना नया state, Uttarakhand।", "Uttarakhand splits off in 3D", "UTTARAKHAND · 2000"),
]
T["T10_cities"] = [
 ("अब असली मज़ा। UP के शहर। हर शहर की अपनी एक पहचान है।", None, "map overview with pillars", "UP KE SHEHAR"),
 ("Lucknow, capital। नवाबी अंदाज़, और Tunday के कबाब।", None, "Lucknow pillar", "LUCKNOW"),
 ("Kanpur, industry का शहर। Leather और mills।", None, "Kanpur", "KANPUR"),
 ("Varanasi, दुनिया के सबसे पुराने ज़िंदा शहरों में से एक। Ghats, Ganga aarti, और Banarasi saree।", None, "Varanasi ghats photo", "VARANASI"),
 ("Prayagraj, संगम और Kumbh का शहर।", None, "Prayagraj", "PRAYAGRAJ"),
 ("Agra, Taj Mahal, और Agra का पेठा।", None, "Agra", "AGRA"),
 ("Ayodhya, भगवान राम की नगरी।", None, "Ayodhya", "AYODHYA"),
 ("Mathura और Vrindavan, Krishna की नगरी, और यहाँ की Holi तो world famous है।", None, "Mathura", "MATHURA · VRINDAVAN"),
 ("Kannauj, जहाँ से हमने कहानी शुरू की थी, आज India की perfume capital है। इत्र का शहर।", None, "Kannauj callback", "KANNAUJ · ITR"),
 ("Firozabad की चूड़ियाँ। इसे कहते हैं सुहाग नगरी।", None, "Firozabad", "FIROZABAD · CHOODIYAN"),
 ("Moradabad का पीतल। पीतल नगरी।", None, "Moradabad", "MORADABAD · BRASS"),
 ("Aligarh के ताले, और Aligarh Muslim University।", None, "Aligarh", "ALIGARH · LOCKS"),
 ("Meerut, cricket bats और sports goods।", None, "Meerut", "MEERUT · SPORTS"),
 ("Bhadohi के carpets, जो पूरी दुनिया में जाते हैं।", None, "Bhadohi", "BHADOHI · CARPETS"),
 ("और Bareilly? अरे, वहीं तो झुमका गिरा था!", None, "Bareilly", "BAREILLY · JHUMKA"),
 ("Malihabad का दशहरी आम, Saharanpur की लकड़ी की नक्काशी।", None, "", ""),
 ("और Noida? दुनिया की सबसे बड़ी mobile phone factories में से एक यहीं है।", None, "Noida", "NOIDA · MOBILES"),
]
T["T11_today"] = [
 ("तो ये है UP। एक हज़ार साल में Kannauj से Lucknow तक।", None, "pull back", ""),
 ("Sultans आए, Mughals आए, Nawab आए, अंग्रेज़ आए।", None, "timeline", ""),
 ("राजा बदले, नाम बदले, capital बदली, border भी बदले।", None, "", ""),
 ("पर गंगा? वो वैसे ही बहती रही।", None, "Ganga glow", ""),
 ("और UP भी, बस वैसे ही चलता रहा। अपने style में।", None, "UP map final", "UTTAR PRADESH"),
 ("अगले episode में, किस state की कहानी सुनना चाहोगे? Comment में बताओ।", None, "end card", "EP 3 ?"),
]
notes = [
 "Maha Kumbh 2025 (13 Jan-26 Feb, 45 days): UP government figure ~66.21-66.30 crore; an official estimate, not independently verified, hence 'सरकारी आँकड़ों के हिसाब से'. US population ~34 crore -> 66 crore is ~2x.",
 "UP population projected ~24.1 crore (Technical Group projections, July 2025). Pakistan ~24 crore, Brazil ~21 crore, so UP would rank about 5th-6th; 'top six' is safe.",
 "UP area 240,928 sq km, 4th largest state after Rajasthan, MP, Maharashtra. 75 districts, 18 divisions.",
 "UP borders Uttarakhand, Himachal Pradesh, Haryana, Delhi, Rajasthan, MP, Chhattisgarh, Jharkhand, Bihar (8 states + Delhi) and Nepal.",
 "UP is India's largest producer of wheat and sugarcane.",
 "Tripartite struggle for Kannauj: Pratiharas, Palas, Rashtrakutas (8th-10th c.).",
 "Mahmud of Ghazni raided Mathura and Kannauj in 1018 (some sources 1018-19).",
 "Gahadavala dynasty ruled Kannauj and Varanasi (c. 1090-1194). Battle of Chandawar 1194: Muhammad of Ghor defeated Jaichand.",
 "Sharqi Sultanate of Jaunpur 1394-1479 (Malik Sarwar). Atala Masjid completed 1408. 'Shiraz-e-Hind' epithet for Jaunpur (traditionally attributed to Shah Jahan).",
 "Kabir, 15th c. weaver-poet of Varanasi. Doha: 'Pothi padhi padhi jag mua, pandit bhaya na koy'.",
 "Panipat 1526. Akbar built Agra Fort (1565-73), Fatehpur Sikri (from 1571), fort at Prayag (1583) and named the city Ilahabad/Illahabas.",
 "Tulsidas began Ramcharitmanas in 1574 (Ayodhya), in Awadhi.",
 "Mumtaz Mahal died 1631; Taj Mahal built c. 1632-1653 (about 20 years). Named one of the New 7 Wonders (2007).",
 "Saadat Khan appointed governor of Awadh 1722. Asaf-ud-Daula moved the capital from Faizabad to Lucknow in 1775. Bara Imambara built 1784 as famine relief; the 'build by day, demolish by night' story is tradition, hence 'कहते हैं'.",
 "Awadh annexed February 1856; Wajid Ali Shah exiled to Calcutta (Metiabruz).",
 "1857: revolt began in Meerut on 10 May. Mangal Pandey was born in Nagwa, Ballia district. Nana Sahib (Kanpur), Begum Hazrat Mahal (Lucknow, siege of the Residency), Rani Lakshmibai (Jhansi). Line from Subhadra Kumari Chauhan's poem 'Jhansi ki Rani'.",
 "1858 Government of India Act: rule passed to the Crown.",
 "United Provinces of Agra and Oudh named in 1902. Kanpur called 'Manchester of the East' for its textile mills.",
 "Anand Bhawan, Allahabad, Nehru family home. Chauri Chaura incident 4 Feb 1922 (Gorakhpur), Gandhi withdrew Non-Cooperation. Kakori train action 9 Aug 1925. Chandrashekhar Azad died in Alfred Park, Allahabad, 27 Feb 1931.",
 "Renamed Uttar Pradesh 24 Jan 1950 (UP Day). Govind Ballabh Pant first CM. Nine PMs have been elected from UP Lok Sabha seats (ETV Bharat count incl. Modi from Varanasi).",
 "Uttarakhand (as Uttaranchal) formed 9 Nov 2000 from UP's hill districts.",
 "City identities: Kannauj perfume (itr) capital; Firozabad glass bangles 'Suhag Nagri'; Moradabad brass 'Peetal Nagri'; Aligarh locks and AMU; Meerut sports goods; Bhadohi carpets; Bareilly 'Jhumka gira re' (song, film Mera Saaya 1966); Malihabad Dasheri mangoes; Saharanpur wood carving; Noida hosts Samsung's large mobile factory (inaugurated 2018, billed as one of the world's largest).",
]
takes, n = [], 1
for name, lines in T.items():
    L = []
    for text, spoken, hero, typed in lines:
        L.append(dict(id=n, text=text, spoken=spoken or text, hero=hero, typed=typed)); n += 1
    takes.append(dict(take=name, lines=L))
json.dump(dict(title="UP — 1000 साल की कहानी (EP 2)", takes=takes, fact_notes=notes), open("script.json", "w"), ensure_ascii=False, indent=1)
chars = sum(len(l["spoken"]) for t in takes for l in t["lines"])
print(n - 1, "lines,", chars, "spoken chars, est", round(chars / 14.0 + (n - 1) * 0.6), "s")
