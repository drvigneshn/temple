"""Put changing pictures of stone into their guides: python3 tools/relief/addpairs.py <folder with the made files> <temple> ..."""
import json,re,shutil,sys
F=sys.argv[1]
for i in sys.argv[2:]:
    P=json.load(open(f'{F}/{i}-pair.json')); P={"file":f"photos/{i}",**{k:v for k,v in P.items() if v}}
    for o in '01':
        for k in('relief','stone'): shutil.copy(f'{F}/{i}-{o}-{k}.webp',f'photos/{i}-{o}-{k}.webp')
    p=f'data/{i}.json'; s=open(p).read(); a=s.index('"rahas"'); s1=s[a:]
    s1=re.sub(r'"pair":\{.*?\},\s*','',s1,count=1) if '"pair"' in s1 else s1
    s1,n=re.subn(r'"k":\s*"[\w-]+"',lambda m:'"pair":'+json.dumps(P),s1,count=1) if '"pair"' not in s1 and re.search(r'"k":\s*"[\w-]+"',s1[:4000]) else (s1.replace('"rahas":{','"rahas":{"pair":'+json.dumps(P)+',',1),1)
    s=s[:a]+s1; g=json.loads(s); assert g['rahas']['pair']==P and 'k' not in g['rahas'],i; open(p,'w').write(s); print(i,'ok')
