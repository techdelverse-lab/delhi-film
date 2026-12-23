"""Edit plan: inserts, chapters, labels. All times are seconds in the source film (24 fps)."""
FPS=24; N=9514
A,S='assets/ai/','assets/stock/'
STK={'nasa/field':'Pulsar simulation · NASA Goddard','nasa/gold':'Pulsar simulation · NASA Goddard','nasa/holes':'Black hole simulation · NASA Goddard','nasa/holes2':'Black hole simulation · NASA Goddard',
 'horsemen':'The Four Horsemen · Albrecht Dürer, c. 1498','odin':'Odin in the Underworld · Henry Fuseli, 1770–72',
 'midnight':'Mount Vesuvius at Midnight · Albert Bierstadt, 1868','vesuvius':'The Eruption of Vesuvius · P.-J. Volaire, 1771',
 'colosseum':'Colosseum, Rome · Poly Haven'}
# start, end, image, (zoom,cx,cy) from -> to
INS=[
(5.17,8.00,'tyrant',(1.0,.5,.5),(1.16,.52,.42)),
(15.12,18.33,'collide',(1.0,.5,.5),(1.22,.52,.45)),
(22.00,24.08,'planet',(1.45,.49,.5),(1.05,.5,.5)),
(58.25,60.92,'planet',(1.5,.38,.45),(1.5,.62,.45)),
(70.25,73.62,'horsemen',(1.0,.5,.5),(1.18,.6,.45)),
(77.08,79.42,'tree',(1.0,.5,.5),(1.3,.5,.45)),
(112.58,115.42,'arena',(1.0,.5,.5),(1.22,.5,.55)),
(115.42,117.12,'colosseum',(1.5,.35,.33),(1.5,.6,.33)),
(141.08,144.92,'pod',(1.0,.5,.5),(1.28,.45,.45)),
(175.25,177.50,'runeking',(1.0,.5,.5),(1.2,.5,.38)),
(177.50,180.62,'ragnarok',(1.22,.42,.42),(1.0,.5,.5)),
(180.62,181.38,'vesuvius',(1.1,.4,.5),(1.16,.35,.5)),
(190.17,191.71,'odin',(1.5,.55,.33),(1.65,.55,.33)),
(193.54,195.21,'runeking',(1.7,.5,.3),(1.5,.5,.35)),
(210.38,214.38,'tree',(1.35,.5,.42),(1.0,.5,.5)),
(242.08,247.46,'wanda',(1.0,.5,.5),(1.3,.5,.42)),
(265.71,267.46,'wanda',(1.5,.72,.4),(1.35,.6,.4)),
(299.25,302.00,'pod',(1.5,.4,.5),(1.25,.45,.5)),
(350.12,351.50,'planet',(1.0,.5,.5),(1.35,.48,.45)),
(364.83,368.50,'tyrant',(1.3,.5,.4),(1.0,.5,.5)),
(368.50,369.21,'midnight',(1.05,.4,.5),(1.1,.4,.5)),
(385.50,389.25,'arena',(1.25,.5,.58),(1.0,.5,.5)),
# stock video (NASA), appended so earlier insert numbers stay stable
(79.42,82.62,'nasa/field',0,0),
(85.58,88.54,'nasa/holes',0,0),
(285.38,287.50,'nasa/gold',0,0),
(348.12,349.83,'nasa/holes2',0,0),
]
# start, tag, title, subtitle
CH=[
(55.75,'BATTLEWORLD','DOOM KE RULES','Sawaal poochna mana hai',None),
(93.71,'CLUE 1 / 7','STEVE ROGERS','Woh hero jo sab yaad rakhega?','STEVE ROGERS'),
(136.75,'CLUE 2 / 7','TONY STARK VARIANT','Suit nahi, dimaag hathiyar hai','TONY STARK VARIANT'),
(170.25,'CLUE 3 / 7','RUNE KING THOR','Sabse exciting fan theory','RUNE KING THOR'),
(234.04,'CLUE 4 / 7','HEROES ZINDA HAIN','Doom ki chauthi galti','WANDA + STRANGE'),
(274.58,'CLUE 5 / 7','JO MARE HI NAHI','Death verify nahi hui','JO MARE HI NAHI'),
(305.00,'CLUE 6 / 7','REED RICHARDS','Doom ka asli rival','REED RICHARDS'),
(339.42,'CLUE 7 / 7','DOOM KA EGO','Sabse badi kamzori',"DOOM KA EGO"),
(351.50,'FINALE','FINAL BATTLE','Ek saath, kayi fronts par','FINAL BATTLE'),
]
def fr(t): return round(t*FPS)
