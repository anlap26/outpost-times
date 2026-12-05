import re,html,json,subprocess,sys
ids={ # id: district
 102:'city-bowl',2045:'city-bowl',2212:'city-bowl',112:'city-bowl',1849:'city-bowl',
 1623:'atlantic',155:'atlantic',
 2157:'southern',103:'southern',118:'southern',2244:'southern',
 2162:'constantia',1976:'constantia',
 145:'northern',
}
def txt(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
out={}
for i,d in ids.items():
    h=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0',f'https://clicks.co.za/store/{i}'],capture_output=True,text=True).stdout
    t=txt(h)
    m=re.search(r'# ?([^#]{2,60}?) Facilities',t) 
    name=re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S)
    a=re.search(r'Address (.*?)\s*(?:Store & pharmacy|Store &|Opening hours)',t)
    f=re.search(r'Facilities (.*?) Address',t)
    ph=re.findall(r'(?:Shop telephone \d|Pharmacy tel)\s*([\d ]{9,15})',t)
    hrs=re.search(r'Opening hours(.*?)(?:Contact Details|\*Call)',t)
    out[i]={'district':d,'name':txt(name.group(1)) if name else None,'fac':f.group(1) if f else None,'addr':a.group(1) if a else None,'tel':ph,'hours':hrs.group(1).strip()[:200] if hrs else None}
    print(i,out[i])
json.dump(out,open('clicks.json','w'),ensure_ascii=False,indent=1)
