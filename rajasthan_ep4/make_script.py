# EP 4: Rajasthan — kile, registan aur har shehar ki pehchaan.
# Each line: (Roman Hinglish caption, spoken text for TTS, hero/visual note, typed label)
# Spoken rules: Hindi/Urdu/Indian names in Devanagari, real English words in Latin, numbers as words,
# expressive eleven_v4 tags, inviting tone (same Viraj voice as EP2/EP3).
import json
T = {}
T["T01_cold_open"] = [
 ("Ek state, jo UK aur Italy, dono se bada hai.", "[curious] दोस्तों, एक ऐसा state… जो UK और Italy, दोनों से बड़ा है।", "thar aerial", "UK < RAJASTHAN"),
 ("Jiska bada hissa registan hai, phir bhi Bharat ke sabse rangeen shehar yahin hain.", "जिसका बड़ा हिस्सा रेगिस्तान है… फिर भी भारत के सबसे रंगीन शहर, यहीं हैं!", "dunes + colour", ""),
 ("Pink City, Blue City, Golden City, City of Lakes. Har shehar ka apna rang.", "[excited] Pink City, Blue City, Golden City, City of Lakes… हर शहर का अपना रंग!", "four cities", ""),
 ("Kile itne, ki ginte-ginte thak jaoge. Aur har kile ke peeche ek kahaani.", "किले इतने, कि गिनते-गिनते थक जाओगे। और हर किले के पीछे… एक कहानी।", "forts", ""),
 ("Prithviraj Chauhan, Rana Kumbha, Maharana Pratap, Sawai Jai Singh. Sab isi mitti se.", "पृथ्वीराज चौहान, राणा कुंभा, महाराणा प्रताप, सवाई जय सिंह… सब इसी मिट्टी से।", "name wall", ""),
 ("Rajasthan. Yaani, rajaon ka sthaan.", "[proudly] राजस्थान। यानी… राजाओं का स्थान।", "title word", "RAJASTHAN"),
 ("Toh chalo, aaj samajhte hain Rajasthan ki kahaani. Kile, registan, aur har shehar ki pehchaan.", "[warmly] तो चलिए, मेरे साथ। आज समझते हैं राजस्थान की कहानी। किले, रेगिस्तान… और हर शहर की पहचान।", "title", "EP 4 · RAJASTHAN"),
]
T["T02_geography"] = [
 ("Pehle map dekho. Rajasthan, Bharat ka sabse bada state hai.", "पहले map देखिए। राजस्थान… भारत का सबसे बड़ा state है।", "india map", ""),
 ("Area kareeb 3 lakh 42 hazaar square kilometre. Desh ka das percent se zyaada.", "Area करीब तीन लाख बयालीस हज़ार square kilometre। यानी देश का दस percent से भी ज़्यादा!", "stats", "3,42,239 KM²"),
 ("41 districts, aur aabaadi kareeb 8 crore. Lagbhag Germany jitni.", "इकतालीस districts… और आबादी करीब आठ करोड़। लगभग Germany जितनी!", "stats", "41 DISTRICTS · ~8 करोड़"),
 ("Pashchim mein Pakistan ka border. Aur aas-paas Punjab, Haryana, UP, MP aur Gujarat.", "पश्चिम में पाकिस्तान का border। और आसपास… पंजाब, हरियाणा, यूपी, एमपी, और गुजरात।", "neighbours", ""),
 ("Beech se tirchhi guzarti hai Aravalli. Duniya ki sabse purani parvat shrinkhalaon mein se ek.", "और बीच से, तिरछी गुज़रती है अरावली… दुनिया की सबसे पुरानी पर्वत शृंखलाओं में से एक।", "aravalli line", "ARAVALLI"),
 ("Aravalli ke pashchim mein Thar registan. Poorab mein upjaau maidan.", "अरावली के पश्चिम में… थार का रेगिस्तान। और पूरब में, उपजाऊ मैदान।", "thar vs plains", "THAR"),
 ("Sabse ooncha point, Mount Abu ka Guru Shikhar. Kareeb 1722 metre.", "सबसे ऊँचा point? माउंट आबू का गुरु शिखर। करीब सत्रह सौ बाईस metre।", "mount abu", "GURU SHIKHAR"),
 ("Nadiyaan kam hain. Chambal, Banas, Mahi, aur Luni, jo aakhir mein khaari ho jaati hai.", "नदियाँ कम हैं। चंबल, बनास, माही… और लूनी, जो आख़िर में खारी हो जाती है।", "rivers", ""),
 ("Isiliye yahan paani hamesha sona raha. Baawdiyaan, johad, aur aaj Indira Gandhi Canal.", "इसीलिए यहाँ पानी, हमेशा सोना रहा। बावड़ियाँ, जोहड़… और आज, इंदिरा गांधी नहर।", "stepwell", "पानी = सोना"),
]
T["T03_ancient"] = [
 ("Ab chalte hain kaafi peechhe.", "अब चलते हैं… काफ़ी पीछे।", "rewind", ""),
 ("Kalibangan mein, Harappa sabhyata ka ek shehar mila. Kareeb 4500 saal se bhi purana.", "कालीबंगा में, हड़प्पा सभ्यता का एक शहर मिला। करीब साढ़े चार हज़ार साल से भी पुराना!", "kalibangan", "KALIBANGAN"),
 ("Wahan duniya ke sabse purane jote hue khet ke nishaan mile.", "[curious] और वहाँ मिले, दुनिया के सबसे पुराने जुते हुए खेत के निशान।", "ploughed field", ""),
 ("Phir aaye Matsya jaise janapad, aur Ashoka ke shilalekh, Bairat mein.", "फिर आए मत्स्य जैसे जनपद… और अशोक के शिलालेख, बैराट में।", "bairat", ""),
 ("Saatvi-aathvi sadi ke aaspaas, yahan ubhre Rajput vansh.", "सातवीं-आठवीं सदी के आसपास… यहाँ उभरे, राजपूत वंश।", "rajput clans", "RAJPUT"),
 ("Gurjara-Pratihara, jinhone Arab hamlon ko roka.", "गुर्जर-प्रतिहार… जिन्होंने अरब हमलों को रोका।", "pratihara", ""),
 ("Aur phir Chauhan, Sisodia, Rathore, Kachhwaha, Bhati. Har vansh ka apna ilaaka, apna kila.", "और फिर चौहान, सिसोदिया, राठौड़, कछवाहा, भाटी… हर वंश का अपना इलाका, अपना किला।", "clan map", ""),
 ("Isiliye Angrezon ke time ise kehte the, Rajputana.", "इसीलिए अंग्रेज़ों के time इसे कहते थे… राजपूताना।", "", "RAJPUTANA"),
]
T["T04_prithviraj"] = [
 ("Baarvi sadi. Ajmer aur Delhi par raaj tha, Prithviraj Chauhan ka.", "बारहवीं सदी। अजमेर और दिल्ली पर राज था… पृथ्वीराज चौहान का।", "prithviraj", "PRITHVIRAJ CHAUHAN"),
 ("1191 mein Tarain ki ladaai mein, unhone Muhammad Ghori ko haraaya.", "ग्यारह सौ इक्यानवे, तराइन की लड़ाई में… उन्होंने मुहम्मद ग़ोरी को हराया!", "tarain 1", "1191 · TARAIN"),
 ("Par agle hi saal, Ghori phir aaya. Aur is baar, Prithviraj haar gaye.", "[serious] पर अगले ही साल, ग़ोरी फिर आया। और इस बार… पृथ्वीराज हार गए।", "tarain 2", "1192"),
 ("Unki kahaani aaj bhi zinda hai, Chand Bardai ke kaavya, Prithviraj Raso mein.", "उनकी कहानी आज भी ज़िंदा है… चंद बरदाई के काव्य, पृथ्वीराज रासो में।", "manuscript", ""),
 ("Lagbhag usi daur mein, Ajmer aaye Sufi sant, Khwaja Moinuddin Chishti.", "[softly] लगभग उसी दौर में, अजमेर आए सूफ़ी संत… ख़्वाजा मोइनुद्दीन चिश्ती।", "ajmer dargah", "AJMER SHARIF"),
 ("Aaj unki dargah par, har dharm ke log chaadar chadhaane aate hain.", "आज उनकी दरगाह पर, हर धर्म के लोग चादर चढ़ाने आते हैं।", "dargah crowd", ""),
]
T["T05_mewar"] = [
 ("Ab chalte hain Mewar. Aur uska garv, Chittorgarh.", "अब चलते हैं मेवाड़। और उसका गर्व… चित्तौड़गढ़।", "chittorgarh", "CHITTORGARH"),
 ("Bharat ke sabse bade kilon mein se ek. Pahaadi par, kai kilometre lamba.", "भारत के सबसे बड़े किलों में से एक। पहाड़ी पर… कई kilometre लंबा।", "chittor aerial", ""),
 ("Is kile ne teen bade ghere dekhe. 1303, 1535, aur 1568.", "इस किले ने तीन बड़े घेरे देखे। तेरह सौ तीन, पंद्रह सौ पैंतीस… और पंद्रह सौ अड़सठ।", "sieges", "1303 · 1535 · 1568"),
 ("Pehla ghera Alauddin Khalji ka tha. Aur isi se judi hai Rani Padmini ki mashhoor kahaani.", "पहला घेरा अलाउद्दीन ख़िलजी का था। और इसी से जुड़ी है, रानी पद्मिनी की मशहूर कहानी।", "khalji siege", ""),
 ("Jo baad mein, Malik Muhammad Jayasi ke kaavya Padmavat se mashhoor hui.", "जो बाद में, मलिक मुहम्मद जायसी के काव्य पद्मावत से मशहूर हुई।", "", "पद्मावत · 1540"),
 ("Pandrahvi sadi mein aaye Rana Kumbha. Unhone Mewar mein darjanon kile banwaaye.", "पंद्रहवीं सदी में आए राणा कुंभा। उन्होंने मेवाड़ में दर्जनों किले बनवाए।", "kumbha", "RANA KUMBHA"),
 ("Kumbhalgarh ki deewar, kareeb 36 kilometre lambi. Kehte hain, duniya ki doosri sabse lambi deewar.", "[excited] कुंभलगढ़ की दीवार… करीब छत्तीस kilometre लंबी! कहते हैं, दुनिया की दूसरी सबसे लंबी दीवार।", "kumbhalgarh wall", "~36 KM"),
 ("Aur Chittor mein, jeet ki yaad mein khada kiya, Vijay Stambh.", "और चित्तौड़ में, जीत की याद में खड़ा किया… विजय स्तंभ।", "vijay stambh", "VIJAY STAMBH"),
 ("Phir 1527 mein, Rana Sanga ne Khanwa mein Babur se takkar li. Par jeet Babur ki hui.", "फिर पंद्रह सौ सत्ताईस में, राणा सांगा ने खानवा में बाबर से टक्कर ली। पर जीत… बाबर की हुई।", "khanwa", "1527 · KHANWA"),
]
T["T06_pratap"] = [
 ("Ab aate hain Mughal. Akbar ki niti thi, ladaai bhi, aur rishte bhi.", "अब आते हैं मुग़ल। अकबर की नीति थी… लड़ाई भी, और रिश्ते भी।", "akbar court", ""),
 ("Amber ke Kachhwaha Mughalon ke saath aa gaye. Raja Man Singh, Akbar ke bade senapati bane.", "आमेर के कछवाहा, मुग़लों के साथ आ गए। राजा मान सिंह, अकबर के बड़े सेनापति बने।", "man singh", ""),
 ("Kai Rajput raja jhuk gaye. Par Mewar nahin jhuka.", "कई राजपूत राजा झुक गए। [proudly] पर मेवाड़… नहीं झुका।", "", ""),
 ("1568 mein Chittor gira. Par Udai Singh ne pehle hi nayi rajdhani basaa li thi, Udaipur.", "पंद्रह सौ अड़सठ में चित्तौड़ गिरा। पर उदय सिंह ने पहले ही नई राजधानी बसा ली थी… उदयपुर।", "udaipur", "UDAIPUR · 1559"),
 ("Unke bete the, Maharana Pratap.", "उनके बेटे थे… महाराणा प्रताप।", "pratap", "MAHARANA PRATAP"),
 ("18 June 1576. Haldighati. Ek taraf Pratap, doosri taraf Akbar ki sena, Man Singh ke saath.", "अठारह जून, पंद्रह सौ छिहत्तर। हल्दीघाटी। एक तरफ़ प्रताप… दूसरी तरफ़ अकबर की सेना, मान सिंह के साथ।", "haldighati", "1576 · HALDIGHATI"),
 ("Ladaai ka koi saaf faisla nahin hua. Par Pratap bach nikle, apne ghode Chetak par.", "लड़ाई का कोई साफ़ फ़ैसला नहीं हुआ। पर प्रताप बच निकले… अपने घोड़े चेतक पर।", "chetak", "CHETAK"),
 ("Kehte hain, Chetak ghayal hokar bhi unhe bachaa kar le gaya.", "[softly] कहते हैं, चेतक घायल होकर भी उन्हें बचाकर ले गया।", "", ""),
 ("Pratap ne haar nahin maani. Aravalli ke jungle-pahaadon se lade, aur Mewar ka bada hissa waapas le liya.", "प्रताप ने हार नहीं मानी। अरावली के जंगल-पहाड़ों से लड़े… और मेवाड़ का बड़ा हिस्सा वापस ले लिया!", "aravalli guerrilla", ""),
]
T["T07_builders"] = [
 ("Ab baat karte hain un rajaon ki, jinhone shehar basaaye.", "अब बात करते हैं, उन राजाओं की… जिन्होंने शहर बसाए।", "", ""),
 ("1156 mein Rawal Jaisal ne banwaaya Jaisalmer ka kila. Peele patthar ka, Sonar Quila.", "ग्यारह सौ छप्पन में, रावल जैसल ने बनवाया जैसलमेर का किला। पीले पत्थर का… सोनार क़िला।", "jaisalmer fort", "SONAR QUILA · 1156"),
 ("Aaj bhi log is kile ke andar rehte hain. Yaani ek zinda kila.", "[curious] और आज भी, लोग इस किले के अंदर रहते हैं। यानी… एक ज़िंदा किला!", "jaisalmer lanes", ""),
 ("1459 mein Rao Jodha ne Jodhpur basaaya, aur chattaan par khada kiya Mehrangarh.", "चौदह सौ उनसठ में, राव जोधा ने जोधपुर बसाया… और चट्टान पर खड़ा किया मेहरानगढ़।", "mehrangarh", "MEHRANGARH · 1459"),
 ("1488 mein Rao Bika ne basaaya Bikaner.", "चौदह सौ अट्ठासी में, राव बीका ने बसाया… बीकानेर।", "bikaner", "BIKANER · 1488"),
 ("Aur 1727 mein, Sawai Jai Singh doosre ne basaaya Jaipur. Poori planning ke saath, seedhi sadkein, chaukor bazaar.", "और सत्रह सौ सत्ताईस में, सवाई जय सिंह द्वितीय ने बसाया जयपुर। पूरी planning के साथ… सीधी सड़कें, चौकोर बाज़ार।", "jaipur grid", "JAIPUR · 1727"),
 ("Jai Singh ko astronomy ka shauk tha. Unhone banwaaya Jantar Mantar.", "जय सिंह को astronomy का शौक़ था। उन्होंने बनवाया… जंतर मंतर।", "jantar mantar", "JANTAR MANTAR"),
 ("Wahan ka Samrat Yantra, duniya ki sabse badi patthar ki dhoop-ghadi.", "वहाँ का सम्राट यंत्र… दुनिया की सबसे बड़ी पत्थर की धूप-घड़ी!", "samrat yantra", ""),
 ("Aaj Jantar Mantar, Jaipur shehar, aur Rajasthan ke chhe pahaadi kile, sab UNESCO World Heritage hain.", "आज जंतर मंतर, जयपुर शहर… और राजस्थान के छह पहाड़ी किले, सब UNESCO World Heritage हैं।", "unesco", "UNESCO ×3"),
]
T["T08_merger"] = [
 ("Atharahvi sadi mein Mughal kamzor hue, aur Maratha hamle badhe.", "अठारहवीं सदी में मुग़ल कमज़ोर हुए… और मराठा हमले बढ़े।", "", ""),
 ("1818 tak zyaadatar riyaasaton ne Angrezon se sandhi kar li.", "अठारह सौ अठारह तक, ज़्यादातर रियासतों ने अंग्रेज़ों से संधि कर ली।", "treaty", "1818"),
 ("Raja apne mahalon mein rahe, par asli taaqat Angrezon ke paas thi.", "राजा अपने महलों में रहे… पर असली ताक़त, अंग्रेज़ों के पास थी।", "palace", ""),
 ("1857 mein yahan bhi chingaari uthi. Kota mein, aur Auwa ke Thakur Kushal Singh ke saath.", "अठारह सौ सत्तावन में यहाँ भी चिंगारी उठी। कोटा में… और आउवा के ठाकुर कुशाल सिंह के साथ।", "1857", "1857"),
 ("1947 mein Azaadi aayi. Par yahan ek state nahin, do darjan se zyaada riyaasatein theen.", "उन्नीस सौ सैंतालीस में आज़ादी आई। पर यहाँ एक state नहीं… दो दर्जन से ज़्यादा रियासतें थीं!", "princely map", "~22 रियासतें"),
 ("Sardar Patel ki pahal par, inhe kai stages mein joda gaya.", "सरदार पटेल की पहल पर, इन्हें कई stages में जोड़ा गया।", "patel", ""),
 ("30 March 1949 ko bana Greater Rajasthan. Isiliye yeh din manaaya jaata hai, Rajasthan Diwas.", "तीस मार्च, उन्नीस सौ उनचास को बना Greater Rajasthan। इसीलिए ये दिन मनाया जाता है… राजस्थान दिवस!", "map merge", "30 MARCH 1949"),
 ("Aur 1956 mein Ajmer aur Mount Abu bhi jud gaye. Tab jaakar bana, aaj ka Rajasthan.", "और उन्नीस सौ छप्पन में अजमेर और माउंट आबू भी जुड़ गए। तब जाकर बना… आज का राजस्थान।", "final map", "1956"),
]
T["T09_today"] = [
 ("Aur aaj ka Rajasthan?", "[curious] और आज का राजस्थान?", "", ""),
 ("Pokhran. Jahan Bharat ne 1974 aur 1998 mein parmaanu pareekshan kiye.", "पोखरण। जहाँ भारत ने उन्नीस सौ चौहत्तर और उन्नीस सौ अट्ठानवे में परमाणु परीक्षण किए।", "pokhran", "POKHRAN"),
 ("Registan mein ab sona hai, dhoop. Bhadla Solar Park, duniya ke sabse bade solar parks mein se ek.", "रेगिस्तान में अब सोना है… धूप! भड़ला Solar Park, दुनिया के सबसे बड़े solar parks में से एक।", "solar", "BHADLA SOLAR"),
 ("Makrana ka sangmarmar, wahi jisse Taj Mahal bana.", "मकराना का संगमरमर… वही, जिससे ताज महल बना।", "marble", "MAKRANA"),
 ("Aur sangeet. Kalbelia nritya, ghoomar, aur Manganiyar gaayak.", "और संगीत! कालबेलिया नृत्य, घूमर… और मांगणियार गायक।", "kalbelia", "KALBELIA"),
 ("Har saal karodon tourists yahan aate hain. Kyunki Rajasthan sirf dekha nahin, mehsoos kiya jaata hai.", "हर साल करोड़ों tourists यहाँ आते हैं। क्योंकि राजस्थान… सिर्फ़ देखा नहीं, महसूस किया जाता है।", "tourists", ""),
]
T["T10_cities"] = [
 ("Ab asli mazaa! Rajasthan ke har shehar ki apni pehchaan.", "[excited] अब असली मज़ा! राजस्थान के हर शहर की… अपनी पहचान।", "city map", ""),
 ("Jaipur, Pink City. Kehte hain 1876 mein, Prince of Wales ke swaagat mein poora shehar gulaabi rang diya gaya.", "जयपुर… Pink City। कहते हैं अठारह सौ छिहत्तर में, Prince of Wales के स्वागत में, पूरा शहर गुलाबी रंग दिया गया।", "jaipur", "JAIPUR"),
 ("Aur Hawa Mahal, 953 jharokhon wala mahal.", "और हवा महल… नौ सौ तिरपन झरोखों वाला महल!", "hawa mahal", "953 झरोखे"),
 ("Jodhpur, Blue City. Mehrangarh ke neeche, neele gharon ka samundar.", "जोधपुर… Blue City। मेहरानगढ़ के नीचे, नीले घरों का समंदर।", "jodhpur", "JODHPUR"),
 ("Udaipur, City of Lakes. Lake Pichola ke kinaare mahal.", "उदयपुर… City of Lakes। झील पिछोला के किनारे महल।", "udaipur", "UDAIPUR"),
 ("Jaisalmer, Golden City. Aur Sam ke ret ke teele.", "जैसलमेर… Golden City। और सम के रेत के टीले।", "jaisalmer", "JAISALMER"),
 ("Bikaner. Bhujia ka shehar, aur oonton ka bhi.", "बीकानेर… भुजिया का शहर। और ऊँटों का भी!", "bikaner", "BIKANER"),
 ("Ajmer mein dargah, aur bagal mein Pushkar. Brahma ji ka mandir, aur mashhoor oont mela.", "अजमेर में दरगाह… और बगल में पुष्कर। ब्रह्मा जी का मंदिर, और मशहूर ऊँट मेला।", "pushkar", "AJMER · PUSHKAR"),
 ("Chittorgarh, Mewar ka garv.", "चित्तौड़गढ़… मेवाड़ का गर्व।", "chittor", "CHITTORGARH"),
 ("Kota, coaching ki rajdhani. Aur Kota ki kachori.", "कोटा… coaching की राजधानी। और कोटा की कचौरी!", "kota", "KOTA"),
 ("Mount Abu, Rajasthan ka akela hill station. Aur Dilwara ke sangmarmar mandir.", "माउंट आबू… राजस्थान का अकेला hill station। और दिलवाड़ा के संगमरमर मंदिर।", "mount abu", "MOUNT ABU"),
 ("Bharatpur mein Keoladeo, pakshiyon ka swarg. Aur Ranthambore mein, baagh.", "भरतपुर में केवलादेव… पक्षियों का स्वर्ग। और रणथंभौर में… बाघ!", "birds tiger", "BHARATPUR · RANTHAMBORE"),
 ("Aur khaana? Dal-baati-churma, ker-sangri, laal maas, ghevar, aur Jodhpur ki pyaaz kachori!", "[excited] और खाना? दाल-बाटी-चूरमा, केर-सांगरी, लाल मांस, घेवर… और जोधपुर की प्याज़ कचौरी!", "food", ""),
 ("Toh aap batao, aapka favourite shehar kaun-sa? Comment mein likho!", "[laughs] तो अब आप बताइए… आपका favourite शहर कौन-सा? Comment में ज़रूर लिखना!", "", "आपका FAVOURITE?"),
]
T["T11_end"] = [
 ("Toh yeh hai Rajasthan. Jahan registan mein bhi, rang kam nahin hote.", "[warmly] तो ये है राजस्थान। जहाँ रेगिस्तान में भी… रंग कम नहीं होते।", "sunset dunes", ""),
 ("Raja gaye, riyaasatein gayin. Par kile aaj bhi khade hain, kahaaniyaan sunaate hue.", "राजा गए, रियासतें गईं। पर किले आज भी खड़े हैं… कहानियाँ सुनाते हुए।", "fort sunset", ""),
 ("Agle episode mein kis state ki kahaani chahiye? Comment mein batao!", "[excited] अब आप बताइए… अगले episode में, किस state की कहानी सुनना चाहोगे? Comment में ज़रूर बताना!", "", ""),
 ("Jitna Jaana, Utna Anjaana. Subscribe karo, XSifar.", "[warmly] जितना जाना… उतना अनजाना। Subscribe करो, एक्स-सिफ़र।", "end card", ""),
]
FACTS = [
 "Rajasthan: largest Indian state, 342,239 km2 (~10.4% of India). 41 districts after the Dec 2024 reversal of 9 new districts. Population ~8 crore (2025 est.), similar to Germany (~8.4 crore). Bigger than UK (243k km2) and Italy (301k km2).",
 "Aravalli: among the world's oldest fold mountains. Guru Shikhar, Mount Abu, 1,722 m. Rivers: Chambal (to Yamuna), Banas, Mahi, Luni (saline downstream, ends in Rann of Kutch). Indira Gandhi Canal from Harike barrage.",
 "Kalibangan (Hanumangarh): Harappan site; early ploughed field evidence (~2800 BCE, i.e. ~4,800 years; 'over 4,500 years'). Matsya janapada; Ashokan edict at Bairat (Viratnagar).",
 "Gurjara-Pratiharas (8th c., Nagabhata I) resisted Arab expansion. Name Rajputana used in the British period; 'Rajasthan' popularised by James Tod (1829).",
 "Prithviraj Chauhan: won First Battle of Tarain 1191, lost 1192 to Muhammad Ghori. Prithviraj Raso attributed to Chand Bardai (legendary content). Moinuddin Chishti settled in Ajmer late 12th c.",
 "Chittorgarh: one of India's largest forts; sieges 1303 (Alauddin Khalji), 1535 (Bahadur Shah of Gujarat), 1567-68 (Akbar). Padmini story popularised by Jayasi's Padmavat (1540) — legend. Rana Kumbha (r. 1433-68): Kumbhalgarh (wall ~36 km, often called second-longest continuous wall), Vijay Stambh. Rana Sanga lost at Khanwa 1527 to Babur.",
 "Amber Kachhwahas allied with Akbar; Man Singh I a top general. Udai Singh II founded Udaipur 1559. Haldighati 18 June 1576: Pratap vs Mughal army under Man Singh; inconclusive, Pratap escaped; Chetak died (tradition). Pratap regained much of Mewar after 1582 (Dewair), not Chittor.",
 "Jaisalmer Fort 1156 (Rawal Jaisal), yellow sandstone, living fort. Jodhpur founded 1459 by Rao Jodha, Mehrangarh. Bikaner 1488 by Rao Bika. Jaipur 1727 by Sawai Jai Singh II, grid plan. Jantar Mantar Jaipur (UNESCO 2010), Samrat Yantra world's largest stone sundial. Hill Forts of Rajasthan (6 forts, UNESCO 2013); Jaipur city UNESCO 2019.",
 "Treaties with the British 1817-18; Rajputana Agency. 1857: Kota uprising; Thakur Kushal Singh of Auwa. Integration in 7 stages 1948-56; Greater Rajasthan inaugurated 30 March 1949 (Rajasthan Diwas); Ajmer and Mount Abu merged 1 Nov 1956. About 19-22 princely states plus chiefships.",
 "Pokhran tests 1974 and 1998. Bhadla Solar Park (~2,245 MW) among the world's largest. Makrana marble used in the Taj Mahal. Kalbelia dance UNESCO intangible heritage (2010).",
 "Cities: Jaipur painted pink for Prince of Wales' 1876 visit (popular account); Hawa Mahal 1799 with 953 jharokhas. Jodhpur blue houses. Udaipur Lake Pichola. Jaisalmer Sam dunes. Bikaneri bhujia (GI). Pushkar Brahma temple and camel fair. Kota coaching hub and kachori. Mount Abu only hill station, Dilwara Jain temples. Keoladeo NP Bharatpur (UNESCO 1985). Ranthambore tigers.",
]
takes, lid = [], 0
for name, lines in T.items():
    L = []
    for text, spoken, hero, typed in lines:
        lid += 1
        L.append({"id": lid, "text": text, "spoken": spoken, "hero": hero, "typed": typed})
    takes.append({"take": name, "lines": L})
json.dump({"title": "Rajasthan — रंग, रेगिस्तान और राजाओं की कहानी (EP 4)", "takes": takes, "fact_notes": FACTS,
           "voice": {"voice_id": "CN3wrf4wja2qO5yPhs0E", "model": "eleven_v4", "name": "Viraj", "style": "expressive, inviting (as EP2/EP3)"}},
          open("script.json", "w"), ensure_ascii=False, indent=1)
for t in takes:
    print(t["take"], len(t["lines"]), len("\n\n".join(l["spoken"] for l in t["lines"])))
print("lines", lid)
