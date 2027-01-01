"""Hindi pages: Bhagi fact-check and basic Russian trainer for Indians."""
import html, json

E = html.escape
BHAGI = "bhagi-in-russia-800000-rubles-maternity-capital"
HI_BHAGI = "/hi/india/" + BHAGI + "/"
TRAINER = "/hi/russian-lessons/"
DATE = "2027-01-01"

CSS = """
body{margin:0;font-family:"Noto Sans Devanagari","Nirmala UI",system-ui,-apple-system,sans-serif;background:#FFF9ED;color:#1f2328;line-height:1.75}
a{color:#C35646}
header{background:#fff;border-bottom:1px solid #e5ded3}
header .w,main,footer .w{max-width:920px;margin:0 auto;padding:14px 16px}
nav{display:flex;gap:12px;flex-wrap:wrap;font-size:14px}
h1{font-size:clamp(24px,4vw,34px);line-height:1.3}
.lead{font-size:18px;color:#333}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{border:1px solid #e5ded3;padding:6px 10px;text-align:left}
.faq dt{font-weight:700;margin-top:10px}
.related-pages{margin:28px 0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.card{border:1px solid #e5ded3;border-radius:10px;background:#fff;padding:12px}
.card a{font-weight:700;text-decoration:none}
footer{border-top:1px solid #e5ded3;background:#fff;margin-top:30px;color:#5c6470;font-size:14px}
.alpha-grid,.phrase-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.alpha-card,.phrase-card{border:1px solid #e5ded3;border-radius:10px;background:#fff;padding:10px;text-align:left}
.alpha-glyph{font-size:24px;font-weight:800;color:#9e3f31}
.tabs,.langbar{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.tab-btn,.speak-btn,.quiz-opt{border:1px solid #e5ded3;background:#fff;border-radius:8px;padding:7px 12px;cursor:pointer;font:inherit}
.tab-btn.active{background:#C35646;color:#fff}
.tab-panel{display:none}.tab-panel.active{display:block}
.quiz-opts{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.quiz-opt.correct{background:#eaf7ef;border-color:#1f7a4c}
.quiz-opt.wrong{background:#fef1f0;border-color:#b42318}
"""

def page_shell(B, path, lang, title, desc, body, alts):
    links = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (hl, B.url(href)) for hl, href in alts)
    kind = "Article" if "bhagi" in path else "WebPage"
    ld = {"@context":"https://schema.org","@type":kind,"headline":title,"name":title,"description":desc,"url":B.url(path),"inLanguage":lang,"datePublished":DATE,"dateModified":DATE,"publisher":{"@type":"Organization","name":"Outpost Times","url":B.url("/")}}
    locale = "hi_IN" if lang == "hi" else "en_US"
    return """<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s | Outpost Times</title><meta name="description" content="%s">
<meta name="robots" content="%s"><link rel="canonical" href="%s">%s
%s
<meta property="og:type" content="article"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:locale" content="%s">
<script type="application/ld+json">%s</script>
<style>%s</style>%s%s
</head><body>
<header><div class="w"><a href="%s"><strong>Outpost Times · India</strong></a>
<nav><a href="%s">India (EN)</a><a href="%s">Индия (RU)</a><a href="%s">Russian trainer</a><a href="%s" lang="hi">Bhagi (HI)</a></nav></div></header>
<main>%s</main>
<footer><div class="w">© Outpost Times · <a href="%s">About</a></div></footer>
</body></html>""" % (lang, E(title), E(desc), B.ROBOTS_INDEX, B.url(path), links, B.icon_links(), E(title), E(desc), B.url(path), locale, json.dumps(ld, ensure_ascii=False), CSS, B.ga_snippet(), B.adsense_snippet(), B.href("/en/india/"), B.href("/en/india/"), B.href("/ru/india/"), B.href(TRAINER), B.href(HI_BHAGI), body, B.href("/en/about/"))

def related_cards(B, items, heading):
    cards = "".join('<div class="card"><a href="%s">%s</a><p>%s</p></div>' % (B.href(href), E(t), E(d)) for t, href, d in items)
    return '<section class="related-pages"><h2>%s</h2><div class="grid">%s</div></section>' % (E(heading), cards)

def bhagi_hi(B):
    title = "Bhagi in Russia और «रूसी लड़की से शादी पर 800,000 रूबल»: दावे की पड़ताल"
    desc = "Bhagi in Russia के 800,000 रूबल वाले दावे की पड़ताल: मैटरनिटी कैपिटल क्या है, किसे मिलता है, 1 फरवरी 2027 से राशि, और ब्लॉगर के साथ क्या हुआ इसकी पुष्टि।"
    alts = [("hi", HI_BHAGI), ("en", "/en/india/" + BHAGI + "/"), ("ru", "/ru/india/" + BHAGI + "/"), ("x-default", "/en/india/" + BHAGI + "/")]
    body = """
<h1>%s</h1>
<p class="lead">%s</p>
<p>दिसंबर 2026 के अंत में सेंट पीटर्सबर्ग में रहने वाले भारतीय ब्लॉगर Bhagi के वीडियो वायरल हुए, जिनमें रूसी महिला से शादी और 800,000 रूबल की बात थी। यह लेख मीडिया रिपोर्ट के आधार पर दावे की जाँच करता है। जो बात स्रोत पुष्टि करते हैं, उसे हम अलग रखते हैं।</p>
<h2>दावा क्या था</h2>
<p>IndiaTimes, RTVI और सेंट पीटर्सबर्ग के अखबारों के अनुसार वीडियो में कहा गया कि रूस उन लोगों को 800 हजार रूबल देता है जो रूसी लड़की से शादी करते हैं और वहाँ बच्चा पैदा करते हैं, और इसे मैटरनिटी कैपिटल कहते हैं। एक क्लिप पर अंग्रेज़ी में “Marry Russian And Get 8 Lakh Rupees” जैसी लिखावट बताई गई।</p>
<p>सिर्फ शादी से मैटरनिटी कैपिटल नहीं मिलता। यह भुगतान बच्चे के जन्म या गोद लेने और नागरिकता की शर्तों से जुड़ा है।</p>
<h2>मैटरनिटी कैपिटल असल में क्या है</h2>
<p>यह बच्चों वाले परिवारों के लिए राज्य सहायता है, शादी के लिए नकद इनाम नहीं। श्रम मंत्रालय के अनुसार राशि घर, बच्चों की शिक्षा, दिव्यांग बच्चों के सामान, माता-पिता की पेंशन बचत, या तीन साल तक के बच्चे के लिए मासिक भुगतान पर खर्च की जा सकती है, अगर परिवार की आय तय सीमा में हो।</p>
<h2>किसे मिलता है</h2>
<p>1 जनवरी 2024 से अधिकार तब बनता है जब बच्चे के जन्म के समय माता या पिता रूस के नागरिक हों और बच्चा जन्म से रूस का नागरिक हो। यह Rossiyskaya Gazeta ने 25 दिसंबर 2023 को लिखा। रूसी महिला से शादी करने वाला विदेशी नागरिक सिर्फ शादी से इसका हकदार नहीं बनता।</p>
<h2>2027 की राशि</h2>
<p>1 अक्टूबर 2026 को श्रम मंत्री अंतोन कोत्याकोव ने कहा कि 1 फरवरी 2027 से मैटरनिटी कैपिटल पहले बच्चे पर 778.5 हजार रूबल और दूसरे बच्चे पर 1,028.7 हजार रूबल तक बढ़ाने की योजना है, अगर पहले बच्चे पर कैपिटल नहीं मिला हो। ये कार्यक्रम की राशियाँ हैं, शादी के लिए 800,000 रूबल नहीं।</p>
<div class="tbl"><table><thead><tr><th>1 फरवरी 2027 से (1 अक्टूबर 2026 का बयान)</th><th>राशि</th></tr></thead><tbody>
<tr><td>पहला बच्चा</td><td>778,500 रूबल</td></tr>
<tr><td>दूसरा बच्चा, अगर पहले पर कैपिटल नहीं मिला</td><td>1,028,700 रूबल</td></tr>
<tr><td>दूसरे बच्चे के लिए अतिरिक्त, अगर पहला 1 जनवरी 2020 के बाद जन्मा</td><td>250,300 रूबल</td></tr>
</tbody></table></div>
<h2>ब्लॉगर के साथ क्या हुआ</h2>
<p>लगभग 22–23 दिसंबर 2026 को «रूसी समुदाय ऑफ़ पेत्रोग्राद» के टेलीग्राम चैनल पर वीडियो आए, जिनमें रिपोर्टों के अनुसार ब्लॉगर को घर के पास पीटा गया, घुटनों पर बिठाया गया और माफी मँगवाई गई। Kommersant ने 23 दिसंबर 2026 को लिखा कि इन वीडियो के बाद सेंट पीटर्सबर्ग पुलिस ने जाँच शुरू की। IndiaTimes ने उसी दिन लिखा कि औपचारिक आरोप की सार्वजनिक पुष्टि तब नहीं थी।</p>
<p>Bhagi ने मूल पोस्ट हटाए और माफी के वीडियो रिकॉर्ड किए। RTVI के हवाले से उन्होंने कहा कि लोगों ने उन्हें गलत समझा, रूसी लड़की से शादी के लिए न आएँ, और रूसी सरकार भारतीयों को 800 हजार रूबल या रुपये नहीं देती।</p>
<p>25 दिसंबर 2026 को Fontanka ने लिखा कि Bhagi ने अपने सोशल मीडिया अकाउंट हटा दिए, और उनकी जानकारी में उन्होंने पुलिस में शिकायत नहीं दी।</p>
<h2>क्या उन्हें गिरफ्तार, जुर्माना या जेल हुई?</h2>
<p>1 जनवरी 2027 तक मिली रिपोर्टों में इसकी पुष्टि नहीं है कि Bhagi को इन वीडियो के लिए गिरफ्तार किया गया, जुर्माना हुआ, दोषी ठहराया गया या जेल भेजा गया। पुष्टि यह है कि उन्हें पीटा गया, उन्होंने माफी माँगी, पोस्ट और बाद में अकाउंट हटाए, और पुलिस ने मारपीट के वीडियो पर जाँच शुरू की। उस जाँच का नतीजा मिली रिपोर्टों में नहीं बताया गया। हम यह नहीं कहते कि राज्य ने उन्हें दंडित किया।</p>
<h2>स्रोत</h2>
<ul>
<li><a href="https://www.indiatimes.com/trending/indian-vlogger-bhagi-beaten-in-russia-as-ultra-right-group-forces-apology-over-his-false-marriage-and-maternity-benefit-claims/articleshow/136989859.html" rel="nofollow noopener" target="_blank">IndiaTimes, 23 Dec 2026</a></li>
<li><a href="https://www.fontanka.ru/2026/12/25/76858463/" rel="nofollow noopener" target="_blank">Fontanka, 25 Dec 2026</a></li>
<li><a href="https://www.kommersant.ru/doc/9207228" rel="nofollow noopener" target="_blank">Kommersant, 23 Dec 2026</a></li>
<li><a href="https://mintrud.gov.ru/social/family/356" rel="nofollow noopener" target="_blank">Ministry of Labour, 1 Oct 2026</a></li>
</ul>
<p><a href="%s">English</a> · <a href="%s">Русский</a></p>
""" % (E(title), E(desc), B.href("/en/india/" + BHAGI + "/"), B.href("/ru/india/" + BHAGI + "/"))
    body += related_cards(B, [
        ("Moving from India to Russia", "/en/india/moving-from-india-to-russia-2027/", "Visas, e-visa, registration, rent and banking."),
        ("Russian student visa for Indians", "/en/india/russia-student-visa-for-indians-2027/", "Why study needs a consular visa."),
        ("Indian students in Russian medical universities", "/en/india/indian-students-russian-medical-universities-2027/", "NMC rules before you pay tuition."),
        ("Russia work permit for Indian workers", "/en/india/russia-work-permit-for-indian-workers-2027/", "The 2026 employment agreement."),
        ("Cost of living in Moscow vs St Petersburg", "/en/india/cost-of-living-moscow-vs-st-petersburg-2027/", "Average rent in the second half of 2026."),
        ("Basic Russian trainer for Indians", TRAINER, "Alphabet, phrases and a quiz, with Hindi labels."),
    ], "यह भी पढ़ें")
    faq = [
        ("क्या रूस रूसी लड़की से शादी पर 800,000 रूबल देता है?", "नहीं। वीडियो में 800,000 रूबल मैटरनिटी कैपिटल का गलत वर्णन है।"),
        ("क्या Bhagi को जेल हुई?", "मिली रिपोर्टों में गिरफ्तारी, जुर्माने या जेल की पुष्टि नहीं है।"),
    ]
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    body += "<h2>सवाल</h2><dl class=\"faq\">" + "".join("<dt>%s</dt><dd>%s</dd>" % (E(q), E(a)) for q,a in faq) + "</dl>"
    body += '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False)
    B.write(HI_BHAGI, page_shell(B, HI_BHAGI, "hi", title, desc, body, alts))

TRAINER_JS = r"""
(function(){
  const ALPHABET = [
    ["А а","a","अ"],["Б б","b","ब"],["В в","v","व"],["Г г","g","ग"],["Д д","d","द"],
    ["Е е","ye","ये"],["Ё ё","yo","यो"],["Ж ж","zh","झ़"],["З з","z","ज़"],["И и","i","इ"],
    ["Й й","y","य"],["К к","k","क"],["Л л","l","ल"],["М м","m","म"],["Н н","n","न"],
    ["О о","o","ओ"],["П п","p","प"],["Р р","r","र"],["С с","s","स"],["Т т","t","त"],
    ["У у","u","उ"],["Ф ф","f","फ़"],["Х х","kh","ख़"],["Ц ц","ts","त्स"],["Ч ч","ch","च"],
    ["Ш ш","sh","श"],["Щ щ","shch","श्च"],["Ъ ъ","hard sign","—"],["Ы ы","y","इ/उ"],
    ["Ь ь","soft sign","—"],["Э э","e","ए"],["Ю ю","yu","यू"],["Я я","ya","या"]
  ];
  const PHRASES = [
    ["Здравствуйте","Zdravstvuyte","Hello (formal)","नमस्ते (औपचारिक)"],
    ["Привет","Privet","Hi","नमस्ते / हाय"],
    ["Спасибо","Spasibo","Thank you","धन्यवाद"],
    ["Пожалуйста","Pozhaluysta","Please / you're welcome","कृपया"],
    ["Извините","Izvinite","Excuse me / sorry","माफ़ कीजिए"],
    ["Да","Da","Yes","हाँ"],
    ["Нет","Net","No","नहीं"],
    ["До свидания","Do svidaniya","Goodbye","अलविदा"],
    ["Доброе утро","Dobroye utro","Good morning","सुप्रभात"],
    ["Добрый вечер","Dobryy vecher","Good evening","शुभ संध्या"],
    ["Меня зовут...","Menya zovut","My name is...","मेरा नाम ... है"],
    ["Как дела?","Kak dela?","How are you?","आप कैसे हैं?"],
    ["Хорошо","Khorosho","Good / fine","अच्छा"],
    ["Я из Индии","Ya iz Indii","I am from India","मैं भारत से हूँ"],
    ["Я не понимаю","Ya ne ponimayu","I don't understand","मैं समझ नहीं पाया"],
    ["Говорите медленнее","Govorite medlenneye","Speak more slowly","धीरे बोलिए"],
    ["Сколько это стоит?","Skolko eto stoit?","How much is this?","यह कितने का है?"],
    ["Где метро?","Gde metro?","Where is the metro?","मेट्रो कहाँ है?"],
    ["Мне нужна помощь","Mne nuzhna pomoshch","I need help","मुझे मदद चाहिए"],
    ["Очень приятно","Ochen priyatno","Nice to meet you","आपसे मिलकर खुशी हुई"],
    ["Я студент","Ya student","I am a student","मैं छात्र हूँ"],
    ["Где университет?","Gde universitet?","Where is the university?","विश्वविद्यालय कहाँ है?"],
    ["Вода","Voda","Water","पानी"],
    ["Счёт, пожалуйста","Schyot, pozhaluysta","The bill, please","बिल दीजिए"],
    ["Можно?","Mozhno?","May I?","क्या मैं कर सकता हूँ?"],
    ["Помогите","Pomogite","Help","मदद कीजिए"],
    ["Я учу русский язык","Ya uchu russkiy yazyk","I am learning Russian","मैं रूसी सीख रहा हूँ"],
    ["Повторите, пожалуйста","Povtorite, pozhaluysta","Please repeat","कृपया दोहराइए"],
    ["Спокойной ночи","Spokoynoy nochi","Good night","शुभ रात्रि"],
    ["До встречи","Do vstrechi","See you","फिर मिलेंगे"]
  ];
  let rate = 1, voice = null, hi = false;
  function loadVoices(){
    if(!("speechSynthesis" in window)) return;
    voice = (speechSynthesis.getVoices()||[]).find(v => (v.lang||"").toLowerCase().startsWith("ru")) || null;
  }
  if("speechSynthesis" in window){ loadVoices(); speechSynthesis.onvoiceschanged = loadVoices; }
  function speak(text){
    if(!("speechSynthesis" in window)) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "ru-RU"; if(voice) u.voice = voice; u.rate = rate;
    speechSynthesis.speak(u);
  }
  const alpha = document.getElementById("alpha-grid");
  ALPHABET.forEach(function(row){
    const b = document.createElement("button");
    b.type = "button"; b.className = "alpha-card";
    b.innerHTML = '<div class="alpha-glyph">'+row[0]+'</div><div>'+row[1]+'</div><div lang="hi">'+row[2]+'</div>';
    b.addEventListener("click", function(){ speak(row[0].split(" ")[0]); });
    alpha.appendChild(b);
  });
  const list = document.getElementById("phrase-list");
  PHRASES.forEach(function(p){
    const d = document.createElement("div");
    d.className = "phrase-card";
    d.innerHTML = '<strong>'+p[0]+'</strong><div>'+p[1]+'</div><div>'+p[2]+'</div><div lang="hi">'+p[3]+'</div><button type="button" class="speak-btn">Play / सुनें</button>';
    d.querySelector("button").addEventListener("click", function(){ speak(p[0]); });
    list.appendChild(d);
  });
  document.querySelectorAll(".tab-btn[data-tab]").forEach(function(btn){
    btn.addEventListener("click", function(){
      document.querySelectorAll(".tab-btn[data-tab]").forEach(function(x){ x.classList.remove("active"); });
      document.querySelectorAll(".tab-panel").forEach(function(x){ x.classList.remove("active"); });
      btn.classList.add("active");
      document.getElementById(btn.dataset.tab).classList.add("active");
    });
  });
  document.querySelectorAll("[data-rate]").forEach(function(btn){
    btn.addEventListener("click", function(){ rate = parseFloat(btn.dataset.rate); });
  });
  const langBtn = document.getElementById("ui-lang");
  function applyLang(){
    document.documentElement.lang = hi ? "hi" : "en";
    document.querySelectorAll("[data-en]").forEach(function(el){ el.textContent = hi ? el.dataset.hi : el.dataset.en; });
    langBtn.textContent = hi ? "English" : "हिन्दी";
  }
  langBtn.addEventListener("click", function(){ hi = !hi; applyLang(); });
  let items = [], idx = 0, score = 0, answered = false;
  function shuffle(a){ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); const t=a[i]; a[i]=a[j]; a[j]=t; } return a; }
  function start(){
    score=0; idx=0;
    items = shuffle(PHRASES).slice(0,10).map(function(p){
      const wrong = shuffle(PHRASES.filter(function(x){ return x[0]!==p[0]; })).slice(0,3).map(function(x){ return x[2]; });
      return {q:p[0], ans:p[2], opts:shuffle([p[2]].concat(wrong))};
    });
    show();
  }
  function show(){
    const stage = document.getElementById("quiz-stage");
    if(idx>=items.length){
      stage.innerHTML = '<p><strong>Score: '+score+' / '+items.length+'</strong></p><button type="button" class="tab-btn" id="again">Try again</button>';
      document.getElementById("again").onclick = start;
      return;
    }
    answered=false;
    const cur = items[idx];
    stage.innerHTML = '<p>Question '+(idx+1)+' / '+items.length+' · Score '+score+'</p><p style="font-size:28px"><strong>'+cur.q+'</strong></p><button type="button" class="speak-btn" id="qs">Play</button><div class="quiz-opts" id="opts"></div><p id="fb"></p><button type="button" class="tab-btn" id="nx" style="display:none">Next</button>';
    document.getElementById("qs").onclick = function(){ speak(cur.q); };
    cur.opts.forEach(function(opt){
      const b=document.createElement("button"); b.type="button"; b.className="quiz-opt"; b.textContent=opt;
      b.onclick=function(){
        if(answered) return; answered=true;
        document.querySelectorAll("#opts button").forEach(function(x){ x.disabled=true; if(x.textContent===cur.ans) x.classList.add("correct"); });
        if(opt===cur.ans){ score++; document.getElementById("fb").textContent="Correct"; }
        else { b.classList.add("wrong"); document.getElementById("fb").textContent="Answer: "+cur.ans; }
        document.getElementById("nx").style.display="inline-block";
      };
      document.getElementById("opts").appendChild(b);
    });
    document.getElementById("nx").onclick=function(){ idx++; show(); };
  }
  start();
})();
"""

def trainer(B):
    title = "Basic Russian trainer for Indians: alphabet, phrases and quiz"
    desc = "Free browser trainer for Indian learners: 33 Cyrillic letters with audio, 30 basic Russian phrases with English and Hindi meanings, and a 10-question quiz."
    alts = [("en", TRAINER), ("hi", TRAINER), ("x-default", TRAINER)]
    body = """
<div class="langbar"><button type="button" class="tab-btn" id="ui-lang">हिन्दी</button>
<button type="button" class="tab-btn" data-rate="1">1.0x</button>
<button type="button" class="tab-btn" data-rate="0.7">0.7x</button></div>
<h1 data-en="Basic Russian trainer for Indians" data-hi="भारतीयों के लिए बुनियादी रूसी ट्रेनर">Basic Russian trainer for Indians</h1>
<p class="lead" data-en="Learn the Cyrillic alphabet, 30 useful phrases and check yourself with a short quiz. Audio uses the browser voice ru-RU." data-hi="सिरिलिक वर्णमाला और 30 उपयोगी वाक्य सीखें और छोटे क्विज़ से खुद को जाँचें। आवाज़ ब्राउज़र की ru-RU आवाज़ से आती है।">Learn the Cyrillic alphabet, 30 useful phrases and check yourself with a short quiz. Audio uses the browser voice ru-RU.</p>
<div class="tabs">
<button type="button" class="tab-btn active" data-tab="tab-alpha" data-en="Alphabet" data-hi="वर्णमाला">Alphabet</button>
<button type="button" class="tab-btn" data-tab="tab-phrases" data-en="Phrases" data-hi="वाक्य">Phrases</button>
<button type="button" class="tab-btn" data-tab="tab-quiz" data-en="Quiz" data-hi="क्विज़">Quiz</button>
</div>
<section class="tab-panel active" id="tab-alpha"><div class="alpha-grid" id="alpha-grid"></div></section>
<section class="tab-panel" id="tab-phrases"><div class="phrase-list" id="phrase-list"></div></section>
<section class="tab-panel" id="tab-quiz"><div id="quiz-stage"></div></section>
<p>This page is a practice tool. It is not a paid course and does not promise a certificate.</p>
"""
    body += related_cards(B, [
        ("Moving from India to Russia", "/en/india/moving-from-india-to-russia-2027/", "Visas, registration, rent, bank and SIM."),
        ("Russian student visa for Indians", "/en/india/russia-student-visa-for-indians-2027/", "Invitation and consular student visa."),
        ("Indian students in Russian medical universities", "/en/india/indian-students-russian-medical-universities-2027/", "NMC rules for MBBS."),
        ("Bhagi in Russia fact-check", "/en/india/" + BHAGI + "/", "What the 800,000 rubles claim really refers to."),
        ("Bhagi in Russia, Hindi", HI_BHAGI, "वही पड़ताल हिन्दी में।"),
        ("India hub", "/en/india/", "All India guides."),
    ], "Read also / यह भी पढ़ें")
    body += "<script>" + TRAINER_JS + "</script>"
    B.write(TRAINER, page_shell(B, TRAINER, "en", title, desc, body, alts))

def build(B, date=DATE):
    bhagi_hi(B)
    trainer(B)
    return [(HI_BHAGI, date), (TRAINER, date)]



def polish(B):
    """Add Hindi hreflang on the Bhagi ru/en pages, rename the related block, and link the trainer."""
    import os
    root = B.OUT
    for lang in ("en", "ru"):
        fp = os.path.join(root, lang, "india", BHAGI, "index.html")
        if not os.path.exists(fp):
            continue
        html = open(fp, encoding="utf-8").read()
        tag = '<link rel="alternate" hreflang="hi" href="%s">' % B.url(HI_BHAGI)
        if 'hreflang="hi"' not in html:
            html = html.replace('<link rel="alternate" hreflang="x-default"', tag + '<link rel="alternate" hreflang="x-default"', 1)
        open(fp, "w", encoding="utf-8").write(html)

    headings = {"en": "Read also", "ru": "Вам будет интересно"}
    trainer_label = {"en": "Basic Russian trainer for Indians", "ru": "Тренажёр русского языка для индийцев"}
    trainer_desc = {
        "en": "Cyrillic alphabet with audio, 30 phrases and a quiz. English, with a Hindi switch.",
        "ru": "Кириллица с озвучкой, 30 фраз и квиз. Интерфейс на английском, есть переключение на хинди.",
    }
    for lang in ("en", "ru"):
        base = os.path.join(root, lang, "india")
        if not os.path.isdir(base):
            continue
        for dirpath, dirs, files in os.walk(base):
            if "index.html" not in files:
                continue
            fp = os.path.join(dirpath, "index.html")
            html = open(fp, encoding="utf-8").read()
            marker = 'class="related-pages"'
            if marker not in html:
                continue
            html = html.replace(">Related guides</h2>", ">" + headings[lang] + "</h2>")
            html = html.replace(">Читайте также</h2>", ">" + headings[lang] + "</h2>")
            related = html.split(marker, 1)[1]
            if "/hi/russian-lessons/" not in related:
                card = (
                    '<div class="card"><span class="pill guide">%s</span> '
                    '<h3><a href="%s">%s</a></h3><p>%s</p></div>'
                    % ("Guides" if lang == "en" else "Гиды", B.href(TRAINER), trainer_label[lang], trainer_desc[lang])
                )
                end = "<!-- related:end -->"
                pos = html.find(end)
                if pos != -1:
                    close = html.rfind("</div>", 0, pos)
                    if close != -1:
                        html = html[:close] + card + html[close:]
            open(fp, "w", encoding="utf-8").write(html)
