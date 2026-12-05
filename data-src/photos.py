import json,re,sys,urllib.request,urllib.parse,html,os,io
from PIL import Image
API='https://commons.wikimedia.org/w/api.php'
UA={'User-Agent':'OutpostTimesBot/1.0 (anlap26 github pages; contact via repo)'}
def api(**p):
    p['format']='json'
    u=API+'?'+urllib.parse.urlencode(p)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
OK=re.compile(r'^(CC0|Public domain|PD|CC BY(-SA)?( [0-9.]+)?|CC BY-SA|CC-BY|Pexels|Unsplash)',re.I)
def cands(q,n=25):
    r=api(action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|size|extmetadata|mime',iiurlwidth=1800)
    out=[]
    for p in (r.get('query',{}).get('pages',{}) or {}).values():
        ii=(p.get('imageinfo') or [{}])[0]
        if not ii or ii.get('mime')!='image/jpeg': continue
        w,h=ii['width'],ii['height']
        md=ii.get('extmetadata',{})
        lic=md.get('LicenseShortName',{}).get('value','')
        if not OK.match(lic): continue
        if 'ND' in lic or 'NC' in lic: continue
        if w<2400 or not (1.35<=w/h<=2.1): continue
        art=re.sub(r'<[^>]+>','',html.unescape(md.get('Artist',{}).get('value','')))[:80].strip()
        out.append(dict(title=p['title'],lic=lic,artist=art,w=w,h=h,thumb=ii['thumburl'],page=ii['descriptionurl'],lu=md.get('LicenseUrl',{}).get('value',''),idx=p.get('index',99)))
    out.sort(key=lambda x:x['idx'])
    return out
if __name__=='__main__':
    for q in sys.argv[1:]:
        print('##',q)
        for c in cands(q)[:4]: print('  ',c['title'][:70],'|',c['lic'],'|',c['artist'][:30],'|',c['w'],c['h'])
