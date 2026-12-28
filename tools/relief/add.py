"""Put a carving into a guide: python3 tools/relief/add.py <folder with the made files> <texts.json>
texts.json: {temple: {alt, y?, r, acts:{t,x,r,p}}}. A temple with a photograph keeps it at the top and gets the carving further down."""
import json,re,shutil,sys
F,J=sys.argv[1:3]; S={t['id']:t for t in json.load(open('data/temples.json'))['temples']}
CAP=["Our own drawing, made on a computer from what the books tell. It is not a photograph, nor an exact copy of what stands in the temple.","நூல்கள் சொல்வதை வைத்து நாங்கள் கணினியில் வரைந்த ஓவியம். புகைப்படம் அல்ல; கோயிலில் இருப்பதன் நேர் நகலும் அல்ல."]
for i,v in json.load(open(J)).items():
    m=re.search(r'^\S+ (\d+) (\d+) "h": (\[.*\])',open(f'{F}/{i}.txt').read(),re.M); lo,hi,W,H=json.loads(m[3])
    for k in('relief','stone'): shutil.copy(f'{F}/{i}-{k}.webp',f'photos/{i}-{k}.webp')
    P={"src":f"photos/{i}-relief.webp","w":int(m[1]),"h":int(m[2]),**({"y":v['y']} if 'y' in v and not S[i].get('img') else {}),"stone":f"photos/{i}-stone.webp","deep":[lo,hi,W,H],"alt":v['alt'],"cap":CAP,"r":v['r']}
    p=f'data/{i}.json'; s=open(p).read(); g=json.loads(s); A=v['acts']; D=lambda o:json.dumps(o,ensure_ascii=False)
    assert 'acts' not in g,i
    if S[i].get('img') or 'photo' in g: A={"pic":P,**A}; new=f'"acts":{D(A)},\n'
    else: new=f'"photo":{D(P)},\n"acts":{D(A)},\n'
    k=re.search(r'^\s*"(rahas|walk|special|stories)"\s*:',s,re.M); s=s[:k.start()]+new+s[k.start():]; json.loads(s); open(p,'w').write(s); print(i,'ok')
