import re,html,subprocess
def get(u): return subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
U={'AISCT':'https://www.aisct.org/contact-us/','Reddam Constantia':'https://www.reddam.house/constantia/contact','Reddam Atlantic':'https://www.reddam.house/atlantic-seaboard/contact','Westerford':'https://www.westerford.org.za/contact-us','SACS':'https://www.sacs.org.za/contact-us','Herzlia':'https://www.herzlia.com/contact-us','Bishops':'https://www.bishops.org.za/contact-us','Camps Bay HS':'https://www.cbhs.org.za/contact-us','Wynberg Girls':'https://www.wynbergg.org.za/contact','Rustenburg Girls':'https://www.rustenburggirls.org.za/contact','Durbanville Preparatory':'https://durbanvilleprep.co.za/contact'}
for k,u in U.items():
    h=get(u); s=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',h,flags=re.S|re.I); s=re.sub(r'<[^>]+>',' ',s); s=re.sub(r'\s+',' ',html.unescape(s))
    tel=list(dict.fromkeys(re.findall(r'(?:\+27|\(?021\)?)[\s()0-9-]{8,16}',s)))[:3]
    addr=re.findall(r'[^.]{0,60}(?:Road|Street|Avenue|Drive|Lane)[^.]{0,60}\d{4}',s)[:2]
    print(k,len(h),tel,addr)
