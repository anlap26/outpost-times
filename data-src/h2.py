import re,html,subprocess
def get(u): return subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0',u],capture_output=True,text=True).stdout
def t(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',h,flags=re.S|re.I).replace('<',' <'))) 
for u in ['https://www.lifehealthcare.co.za/hospitals/western-cape/cape-town/life-claremont-hospital/',
          'https://www.netcarehospitals.co.za/Hospitals/Netcare-Christiaan-Barnard-Memorial-Hospital',
          'https://www.netcarehospitals.co.za/Hospitals/Netcare-UCT-Private-Academic-Hospital',
          'https://www.mediclinic.co.za/en/constantiaberg/contact.html','https://www.mediclinic.co.za/en/durbanville/contact.html']:
    h=get(u); s=re.sub(r'<[^>]+>',' ',h); s=re.sub(r'\s+',' ',html.unescape(s))
    print('==',u,len(h)); 
    for k in ['Physical address','Physical Address','Telephone','Emergency']:
        i=s.find(k)
        if i>=0: print(k,':',s[i:i+160]); 
