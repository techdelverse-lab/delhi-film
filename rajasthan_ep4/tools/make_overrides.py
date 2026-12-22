# Line boundaries per take: match each line's first spoken word in the word timings (works for
# TTS alignments and for transcripts with digits), then cut in the silence between the lines.
import json,subprocess,re
d=json.load(open('script.json')); W=json.load(open('audio/elevenlabs_words.json'))
def sil(wav):
    o=subprocess.run(['ffmpeg','-i',wav,'-af','silencedetect=noise=-40dB:d=0.07','-f','null','-'],capture_output=True,text=True).stderr
    return list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)],[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]))
clean=lambda s: re.sub(r'[\[\]।!?,…\.\'"]','',s).replace('ज़','ज').replace('ं','').replace('ँ','')
cut={}
for t in d['takes']:
    w=[x for x in W[t['take']] if x['type']=='word' and not x['text'].startswith('[')]
    S=sil(f"audio/takes/{t['take']}.wav"); starts=[0]
    for l in t['lines'][1:]:
        sp=[clean(x) for x in l['spoken'].replace('-',' ').split() if not x.startswith('[')]
        first=sp[0]
        cand=[k for k in range(starts[-1]+1,len(w)) if clean(w[k]['text']).split('-')[0]==first]
        two=[k for k in cand if k+1<len(w) and clean(w[k+1]['text']).split('-')[0]==sp[1]]
        three=[k for k in two if k+2<len(w) and clean(w[k+2]['text']).split('-')[0]==sp[2]] if len(sp)>2 else []
        cand=three or two or cand
        if not cand: raise SystemExit(f"{t['take']} line {l['id']}: '{first}' not found")
        gap=[k for k in cand if w[k]['start']-w[k-1]['end']>0.15]
        near=[k for k in gap if k-cand[0]<12]
        starts.append((near or cand)[0])
    for l,j in zip(t['lines'][1:],starts[1:]):
        pe,cs=w[j-1]['end'],w[j]['start']
        c=[(b-a,(a+b)/2) for a,b in S if b>=pe-0.2 and a<=cs+0.05]
        cut[str(l['id'])]=round(max(c)[1] if c else (pe+cs)/2,3)
    print(t['take'],' / '.join(w[j]['text'] for j in starts))
json.dump({'cut_before':cut},open('audio/overrides.json','w'),indent=1)
