import re,html,subprocess
def get(u): return subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='ignore').stdout
U={'Absa':'https://www.absa.co.za/contact-us/','Nedbank':'https://www.nedbank.co.za/content/nedbank/desktop/gt/en/contact-us.html','Capitec':'https://www.capitecbank.co.za/support/contact-us/','Discovery':'https://www.discovery.co.za/bank/contact-us','Tyme':'https://www.tymebank.co.za/contact-us/'}
for k,u in U.items():
    h=get(u); s=re.sub(r'<[^>]+>',' ',h); s=re.sub(r'\s+',' ',html.unescape(s))
    nums=re.findall(r'(?:0860|0800|087|086|011|021)[\s-]?\d{3}[\s-]?\d{3,4}',s)
    print(k,len(h),list(dict.fromkeys(nums))[:8])
