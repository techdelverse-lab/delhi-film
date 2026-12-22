import json,subprocess,sys,os
r=json.load(open(sys.argv[1])); m2t=json.loads(sys.argv[2])
print('all',r['all_completed'],'fail',r['has_failures'])
links={g['generation_id']:g['fallback_download_url'] for g in r['generation_links']}
W=json.load(open('audio/elevenlabs_words.json')) if os.path.exists('audio/elevenlabs_words.json') else {}
for m in r['media']:
    url=links[m['generation_id']]; t=[v for s,v in m2t.items() if s in url][0]
    if not m.get('words'): print('no words',t); 
    out=f'audio/takes/{t}.mp3'
    subprocess.run(['curl','-sS','-o',out,url],check=True)
    W[t]=m.get('words') or W.get(t)
    print(t,m.get('duration_secs'),len(m.get('words') or []))
json.dump(W,open('audio/elevenlabs_words.json','w'),ensure_ascii=False)
