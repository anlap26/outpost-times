import re,html,subprocess,sys
def get(u): return subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
def txt(h):
    s=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',h,flags=re.S|re.I); s=re.sub(r'<[^>]+>',' ',s); return re.sub(r'\s+',' ',html.unescape(s))
# Herzlia
s=txt(get('https://www.herzlia.com/contact-us'))
i=s.find('Find us'); print('HERZ',s[i:i+500])
for u in ['https://www.reddam.house/constantia/','https://www.reddam.house/','https://www.rustenburggirls.org.za/contact-us/','https://www.westerford.org.za/','https://www.sacs.org.za/','https://www.bishops.org.za/']:
    h=get(u); s=txt(h); print(u,len(h)); 
    for m in list(re.finditer(r'(?:Tel|Phone|Call|Address|Contact)[^.]{0,120}',s))[:3]: print('  ',m.group(0)[:140])
