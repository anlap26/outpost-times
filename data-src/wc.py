import re,html,subprocess
for slug in ['groote-schuur-hospital','tygerberg-hospital','red-cross-war-memorial-childrens-hospital','new-somerset-hospital']:
    h=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','https://www.westerncape.gov.za/health-wellness/facility/'+slug],capture_output=True,text=True).stdout
    t=re.sub(r'<[^>]+>',' ',h); t=re.sub(r'\s+',' ',html.unescape(t))
    i=t.find('Address')
    print(slug,'|',t[i:i+300] if i>=0 else 'NA',len(h))
