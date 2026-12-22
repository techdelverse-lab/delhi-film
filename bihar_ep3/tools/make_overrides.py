import json,subprocess,re
d=json.load(open('script.json')); W=json.load(open('audio/elevenlabs_words.json'))
def sil(wav):
    o=subprocess.run(['ffmpeg','-i',wav,'-af','silencedetect=noise=-40dB:d=0.07','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(s,e))
cut={}; bad=[]
for t in d['takes']:
    w=W.get(t['take'])
    if not w: bad.append(t['take']); continue
    w=[x for x in w if x['type']=='word']
    S=sil(f"audio/takes/{t['take']}.wav")
    i=0
    for k,l in enumerate(t['lines']):
        n=len(l['spoken'].split())
        if k>0:
            pw=w[i-1]; cw=w[i]; pe,cs=pw['end'],cw['start']
            c=[(b-a,(a+b)/2) for a,b in S if b>=pe-0.2 and a<=cs+0.05 and a>pw['start']]
            cut[str(l['id'])]=round(max(c)[1] if c else (pe+cs)/2,3)
        i+=n
    if i!=len(w): print('count mismatch',t['take'],i,len(w))
json.dump({'cut_before':cut},open('audio/overrides.json','w'),indent=1)
print('cuts',len(cut),'no words:',bad)
