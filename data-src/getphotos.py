import json,os,sys,urllib.request,io,time
sys.path.insert(0,'.')
from photos import cands,UA
from PIL import Image
# Write originals to img-src; site-src/build.py (or watermark.py) publishes watermarked copies to docs/assets/img.
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(REPO,'site-src','img-src'); os.makedirs(OUT,exist_ok=True)
WANT={
 'hero-capetown':'Table Mountain Cape Town',
 'bokaap':'Bo-Kaap houses',
 'penguins':'Boulders Beach penguins',
 'airport':'Cape Town International Airport',
 'waterfront':'V&A Waterfront Cape Town',
 'seapoint':'Sea Point promenade Cape Town',
 'camps-bay':'Camps Bay Cape Town',
 'pylons':'Eskom power lines pylons South Africa',
 'dam':'Theewaterskloof Dam',
 'savanna':'Kruger National Park landscape savanna',
 'passport':'passport airplane window travel',
 'rand':'South African rand banknotes',
 'atm':'ATM bank South Africa',
 'pharmacy':'pharmacy shop interior',
 'hospital':'Groote Schuur Hospital',
 'supermarket':'Woolworths supermarket South Africa',
 'rental':'Sea Point apartments Cape Town',
 'school':'school South Africa classroom',
 'bus':'MyCiTi bus Cape Town',
 'homeaffairs':'Department of Home Affairs South Africa',
 'canalwalk':'Canal Walk shopping centre Cape Town',
 'lionshead':'Lion\'s Head Cape Town sunset',
}
only=sys.argv[1:]
credits=json.load(open('credits.json')) if os.path.exists('credits.json') else {}
for k,q in WANT.items():
    if only and k not in only: continue
    if k in credits and os.path.exists(f'{OUT}/{k}-1200.webp'): continue
    try: cs=cands(q)
    except Exception as e: print(k,'ERR',e); continue
    if not cs: print(k,'NONE',q); continue
    c=cs[0]
    try:
        req=urllib.request.Request(c['thumb'],headers=UA); data=urllib.request.urlopen(req,timeout=60).read()
    except Exception as e: print(k,'DLERR',e); time.sleep(2); continue
    im=Image.open(io.BytesIO(data)).convert('RGB')
    w,h=im.size; tw=int(min(w,h*16/9)); th=int(tw*9/16)   # center-crop 16:9
    l=(w-tw)//2; t=(h-th)//2; im=im.crop((l,t,l+tw,t+th))
    for W,qlt in ((1600,70),(1200,72),(600,70)):
        if W>tw and W!=600: continue
        r=im.resize((W,int(W*9/16)),Image.LANCZOS); r.save(f'{OUT}/{k}-{W}.webp','WEBP',quality=qlt,method=6)
    credits[k]={'file':c['title'][5:],'lic':c['lic'],'lic_url':c['lu'],'artist':c['artist'],'page':c['page'],'query':q}
    print(k,'|',c['title'][:60],'|',c['lic'],'|',c['artist'][:25]); time.sleep(1)
json.dump(credits,open('credits.json','w'),ensure_ascii=False,indent=1)
