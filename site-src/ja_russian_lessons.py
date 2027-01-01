"""Japanese-language page (/ja/russian-lessons/) with interactive Russian trainer and free trial lesson sign-up."""
import html, json

E = html.escape
LEADS_EMAIL = "2877novosti@gmail.com"
PAGE_PATH = "/ja/russian-lessons/"
THANKS_PATH = "/ja/russian-lessons/thanks/"

JA_CSS = """
:root{--ac:#C35646;--ac2:#9e3f31;--bg:#FFF9ED;--card:#fff;--t:#1f2328;--m:#5c6470;--b:#e5ded3;--ok:#1f7a4c;--err:#b42318}
*{box-sizing:border-box}
body{margin:0;font-family:"Hiragino Kaku Gothic ProN","Hiragino Sans","Yu Gothic","Meiryo",system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--t);line-height:1.75;font-size:16px}
a{color:var(--ac)}
header{background:#fff;border-bottom:1px solid var(--b);position:sticky;top:0;z-index:20}
header .w{max-width:1040px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header .brand{font-weight:800;font-size:18px;text-decoration:none;color:var(--t);display:flex;align-items:center;gap:8px}
header nav{display:flex;gap:14px;flex-wrap:wrap;font-size:14px}
header nav a{text-decoration:none;color:var(--m);font-weight:600}
header nav a:hover{color:var(--ac)}
main{max-width:1040px;margin:0 auto;padding:24px 16px 56px}
.hero{background:#fff;border:1px solid var(--b);border-radius:16px;padding:28px 24px;margin-bottom:24px;box-shadow:0 4px 18px rgba(0,0,0,.04)}
.hero .badge{display:inline-block;background:#fdebe8;color:var(--ac2);font-weight:700;font-size:13px;padding:4px 12px;border-radius:999px;margin-bottom:10px}
.hero h1{margin:0 0 12px;font-size:clamp(24px,4vw,34px);line-height:1.35}
.hero p{margin:0 0 14px;color:#333}
.hero .cta-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:var(--ac);color:#fff;border:none;border-radius:10px;padding:11px 18px;font-size:15px;font-weight:700;text-decoration:none;cursor:pointer;transition:background .15s}
.btn:hover{background:var(--ac2)}
.btn.sec{background:#fff;color:var(--ac);border:1.5px solid var(--ac)}
.btn.sec:hover{background:#fff3f0}
.why-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:20px 0 30px}
.why-card{background:#fff;border:1px solid var(--b);border-radius:12px;padding:16px 18px}
.why-card h3{margin:0 0 6px;font-size:16px;color:var(--ac2)}
.why-card p{margin:0;font-size:14.5px;color:#444}
.section-box{background:#fff;border:1px solid var(--b);border-radius:16px;padding:24px;margin-bottom:26px}
.section-box h2{margin:0 0 8px;font-size:22px;border-left:4px solid var(--ac);padding-left:10px}
.sub{color:var(--m);font-size:14.5px;margin:0 0 16px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px;border-bottom:1px solid var(--b);padding-bottom:12px}
.tab-btn{background:#f7f2ea;color:var(--t);border:1px solid var(--b);border-radius:999px;padding:8px 16px;font-size:14.5px;font-weight:700;cursor:pointer}
.tab-btn.active{background:var(--ac);color:#fff;border-color:var(--ac)}
.tab-panel{display:none}.tab-panel.active{display:block}
.tts-bar{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;background:#faf6ef;border:1px solid var(--b);border-radius:10px;padding:10px 14px;margin-bottom:16px;font-size:13.5px}
.tts-status{color:var(--m)}
.speed-toggle{display:inline-flex;gap:6px;align-items:center}
.speed-btn{background:#fff;border:1px solid var(--b);border-radius:6px;padding:4px 10px;font-size:13px;cursor:pointer;font-weight:600}
.speed-btn.active{background:var(--ac);color:#fff;border-color:var(--ac)}
.alpha-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(132px,1fr));gap:10px}
.alpha-card{border:1px solid var(--b);border-radius:10px;padding:10px;background:#fff;cursor:pointer;transition:transform .1s,border-color .15s;text-align:left}
.alpha-card:hover,.alpha-card:focus{border-color:var(--ac);transform:translateY(-1px);outline:none}
.alpha-top{display:flex;align-items:baseline;justify-content:space-between}
.alpha-glyph{font-size:24px;font-weight:800;color:var(--ac2)}
.alpha-rom{font-size:12.5px;color:var(--m);font-weight:700}
.alpha-kata{font-size:13.5px;font-weight:700;color:var(--t);margin:2px 0}
.alpha-ex{font-size:12px;color:var(--m);line-height:1.4}
.cat-filter{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.cat-btn{background:#fff;border:1px solid var(--b);border-radius:999px;padding:5px 12px;font-size:13px;cursor:pointer;font-weight:600;color:var(--m)}
.cat-btn.active{background:#1f2328;color:#fff;border-color:#1f2328}
.phrase-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}
.phrase-card{border:1px solid var(--b);border-radius:12px;padding:14px;background:#fff;display:flex;flex-direction:column;justify-content:space-between;gap:8px}
.phrase-ru{font-size:18px;font-weight:800;color:var(--t)}
.phrase-kata{font-size:14px;color:var(--ac2);font-weight:700}
.phrase-rom{font-size:12.5px;color:var(--m)}
.phrase-ja{font-size:14.5px;color:#222;border-top:1px dashed var(--b);padding-top:6px}
.speak-btn{align-self:flex-start;background:#fff5f3;color:var(--ac2);border:1px solid #f0c9c2;border-radius:8px;padding:5px 11px;font-size:13px;font-weight:700;cursor:pointer}
.speak-btn:hover{background:#fde6e1}
.quiz-box{max-width:640px;margin:0 auto}
.quiz-controls{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.quiz-meta{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:700;color:var(--m);margin-bottom:12px}
.quiz-prompt{background:#faf6ef;border:1px solid var(--b);border-radius:12px;padding:20px;text-align:center;margin-bottom:14px}
.quiz-q{font-size:28px;font-weight:800;margin:0 0 8px;color:var(--t)}
.quiz-sub{font-size:14px;color:var(--m);margin:0 0 10px}
.quiz-opts{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:560px){.quiz-opts{grid-template-columns:1fr}}
.quiz-opt{background:#fff;border:1.5px solid var(--b);border-radius:10px;padding:12px 14px;font-size:15px;font-weight:700;cursor:pointer;text-align:left;color:var(--t)}
.quiz-opt:hover:not(:disabled){border-color:var(--ac)}
.quiz-opt.correct{background:#eaf7ef;border-color:var(--ok);color:var(--ok)}
.quiz-opt.wrong{background:#fef1f0;border-color:var(--err);color:var(--err)}
.quiz-fb{min-height:28px;margin:12px 0;font-weight:700;font-size:14.5px}
.form-grid{display:grid;gap:14px;max-width:640px}
.fld{display:flex;flex-direction:column;gap:5px;font-size:14.5px;font-weight:700}
.fld input,.fld select,.fld textarea{font:inherit;font-weight:400;padding:10px 12px;border:1px solid #cfc6b8;border-radius:8px;background:#fff}
.fld textarea{min-height:96px;resize:vertical}
.chk{display:flex;gap:8px;align-items:flex-start;font-size:13.5px;color:#444}
.chk input{margin-top:4px}
.hp{position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden}
.note-box{background:#faf6ef;border:1px solid var(--b);border-radius:10px;padding:12px 14px;font-size:13.5px;color:#444;margin-top:14px}
footer{border-top:1px solid var(--b);background:#fff;padding:20px 16px;text-align:center;font-size:13.5px;color:var(--m)}
footer a{color:var(--m);margin:0 8px}
"""

TRAINER_JS = r"""
(function(){
  const ALPHABET = [
    ["А а","a","ア","арбуз (アルブース) = スイカ"],
    ["Б б","b","ブ / バ","банк (バンク) = 銀行"],
    ["В в","v","ヴ / ヴァ","вода (ヴァダー) = 水"],
    ["Г г","g","グ / ガ","город (ゴーラット) = 都市"],
    ["Д д","d","ド / ダ","дом (ドム) = 家"],
    ["Е е","ye","イェ","есть (イェスチ) = 食べる／ある"],
    ["Ё ё","yo","ヨ","ёлка (ヨールカ) = もみの木"],
    ["Ж ж","zh","ジュ","жизнь (ジーズニ) = 人生"],
    ["З з","z","ズ / ザ","зима (ジマー) = 冬"],
    ["И и","i","イ","имя (イーミャ) = 名前"],
    ["Й й","y","短いイ","май (マイ) = 5月"],
    ["К к","k","ク / カ","кофе (コーフェ) = コーヒー"],
    ["Л л","l","ル / ラ","лампа (ランパ) = ランプ"],
    ["М м","m","ム / マ","мама (マーマ) = 母"],
    ["Н н","n","ヌ / ナ","нет (ニェット) = いいえ"],
    ["О о","o / a","オ（無強勢はア）","окно (アクノー) = 窓"],
    ["П п","p","プ / パ","парк (パルク) = 公園"],
    ["Р р","r","巻き舌のル","работа (ラボー タ) = 仕事"],
    ["С с","s","ス / サ","спасибо (スパシーバ) = ありがとう"],
    ["Т т","t","ト / タ","такси (タクシー) = タクシー"],
    ["У у","u","ウ","утро (ウートラ) = 朝"],
    ["Ф ф","f","フ / ファ","фото (フォータ) = 写真"],
    ["Х х","kh","ハ行の強い息","хорошо (ハラショー) = 良い"],
    ["Ц ц","ts","ツ","центр (ツェントル) = 中心"],
    ["Ч ч","ch","チ","чай (チャイ) = お茶"],
    ["Ш ш","sh","シュ（硬い）","школа (シュコーラ) = 学校"],
    ["Щ щ","shch","シチ（柔らかい）","борщ (ボルシチ) = ボルシチ"],
    ["Ъ ъ","(hard)","硬音記号（発音なし）","объект (アビェクト) = 対象"],
    ["Ы ы","y","イとウの中間","сыр (スィール) = チーズ"],
    ["Ь ь","(soft)","軟音記号（前の音を柔らかく）","день (ジェーニ) = 日"],
    ["Э э","e","エ","это (エータ) = これ"],
    ["Ю ю","yu","ユ","юг (ユーク) = 南"],
    ["Я я","ya","ヤ","яблоко (ヤーブラカ) = りんご"]
  ];

  const PHRASES = [
    // 挨拶・基本 (8)
    {cat:"greet", ru:"Здравствуйте", rom:"Zdravstvuyte", kata:"ズドラーストヴィチェ", ja:"こんにちは（丁寧）"},
    {cat:"greet", ru:"Привет", rom:"Privet", kata:"プリヴェート", ja:"やあ／こんにちは（親しい間柄）"},
    {cat:"greet", ru:"Доброе утро", rom:"Dobroye utro", kata:"ドーブラエ ウートラ", ja:"おはようございます"},
    {cat:"greet", ru:"Добрый вечер", rom:"Dobryy vecher", kata:"ドーブルィ ヴェーチェル", ja:"こんばんは"},
    {cat:"greet", ru:"Спасибо", rom:"Spasibo", kata:"スパシーバ", ja:"ありがとうございます"},
    {cat:"greet", ru:"Пожалуйста", rom:"Pozhaluysta", kata:"パジャールスタ", ja:"お願いします／どういたしまして"},
    {cat:"greet", ru:"Извините", rom:"Izvinite", kata:"イズヴィニーチェ", ja:"すみません／失礼します"},
    {cat:"greet", ru:"До свидания", rom:"Do svidaniya", kata:"ダ スヴィダーニヤ", ja:"さようなら（丁寧）"},
    // 自己紹介・会話 (7)
    {cat:"intro", ru:"Меня зовут...", rom:"Menya zovut...", kata:"ミニャー ザヴート…", ja:"私の名前は…です"},
    {cat:"intro", ru:"Очень приятно", rom:"Ochen' priyatno", kata:"オーチェニ プリヤートナ", ja:"はじめまして／お会いできて嬉しいです"},
    {cat:"intro", ru:"Я из Японии", rom:"Ya iz Yaponii", kata:"ヤー イズ イポーニイ", ja:"私は日本出身です"},
    {cat:"intro", ru:"Как дела?", rom:"Kak dela?", kata:"カク ジラー？", ja:"お元気ですか？"},
    {cat:"intro", ru:"Хорошо, спасибо", rom:"Khorosho, spasibo", kata:"ハラショー、スパシーバ", ja:"元気です、ありがとう"},
    {cat:"intro", ru:"Я учу русский язык", rom:"Ya uchu russkiy yazyk", kata:"ヤー ウチュー ルースキー イズィーク", ja:"私はロシア語を勉強しています"},
    {cat:"intro", ru:"Повторите, пожалуйста", rom:"Povtorite, pozhaluysta", kata:"パフタリーチェ、パジャールスタ", ja:"もう一度おっしゃってください"},
    // 旅行・買い物・食事 (8)
    {cat:"travel", ru:"Сколько это стоит?", rom:"Skol'ko eto stoit?", kata:"スコーリカ エータ ストーイト？", ja:"これはいくらですか？"},
    {cat:"travel", ru:"Где находится метро?", rom:"Gde nakhoditsya metro?", kata:"グジェ ナホージッツァ メトロー？", ja:"地下鉄はどこにありますか？"},
    {cat:"travel", ru:"Счёт, пожалуйста", rom:"Schyot, pozhaluysta", kata:"シチョート、パジャールスタ", ja:"お会計をお願いします"},
    {cat:"travel", ru:"Очень вкусно!", rom:"Ochen' vkusno!", kata:"オーチェニ フクースナ！", ja:"とても美味しいです！"},
    {cat:"travel", ru:"Мне нужна помощь", rom:"Mne nuzhna pomoshch'", kata:"ムニェ ヌジュナー ポーマシチ", ja:"助けが必要です"},
    {cat:"travel", ru:"Можно оплатить картой?", rom:"Mozhno oplatit' kartoy?", kata:"モージュナ アプラチーチ カールタイ？", ja:"カードで支払えますか？"},
    {cat:"travel", ru:"Воду без газа, пожалуйста", rom:"Vodu bez gaza, pozhaluysta", kata:"ヴォードゥ ベズ ガーザ、パジャールスタ", ja:"炭酸なしの水をお願いします"},
    {cat:"travel", ru:"Я не понимаю", rom:"Ya ne ponimayu", kata:"ヤー ニ パニマーユ", ja:"分かりません"},
    // ビジネス・丁寧表現 (7)
    {cat:"biz", ru:"Рад познакомиться", rom:"Rad poznakomit'sya", kata:"ラート パズナコーミッツァ", ja:"お知り合いになれて光栄です"},
    {cat:"biz", ru:"Говорите, пожалуйста, помедленнее", rom:"Govorite, pozhaluysta, pomedlenneye", kata:"ガヴァリーチェ、パジャールスタ、パメードレンニェエ", ja:"もう少しゆっくり話していただけますか"},
    {cat:"biz", ru:"Давайте созвонимся завтра", rom:"Davayte sozvonimsya zavtra", kata:"ダヴァイチェ サズヴァニームシャ ザーフトラ", ja:"明日お電話（オンライン通話）しましょう"},
    {cat:"biz", ru:"Я отправлю письмо сегодня", rom:"Ya otpravlyu pis'mo segodnya", kata:"ヤー アトプラーヴリュ ピシモー セヴォードニャ", ja:"本日メールをお送りします"},
    {cat:"biz", ru:"Большое спасибо за встречу", rom:"Bol'shoye spasibo za vstrechu", kata:"バリショーエ スパシーバ ザ フストレーチュ", ja:"お時間をいただきありがとうございました"},
    {cat:"biz", ru:"Можем обсудить детали?", rom:"Mozhem obsudit' detali?", kata:"モージェム アプスジーチ ジターリ？", ja:"詳細を相談できますか？"},
    {cat:"biz", ru:"Увидимся на следующей неделе", rom:"Uvidimsya na sleduyushchey nedele", kata:"ウヴィージムシャ ナ スレードゥユシチェイ ニジェーレ", ja:"来週お会いしましょう"}
  ];

  let speechRate = 1.0;
  let ruVoice = null;

  function detectVoices(){
    const st = document.getElementById("tts-status");
    if(!("speechSynthesis" in window)){
      if(st) st.textContent = "お使いのブラウザは音声読み上げ非対応のため、カタカナ発音ガイドをご利用ください。";
      return;
    }
    const voices = window.speechSynthesis.getVoices() || [];
    ruVoice = voices.find(v => (v.lang || "").toLowerCase().startsWith("ru")) || null;
    if(st){
      st.textContent = ruVoice
        ? "ロシア語音声（ru-RU）再生に対応しています。文字やフレーズを押して発音を確認できます。"
        : "お使いの端末にロシア語音声が未インストールの場合、標準音声での再生または無音になることがあります。カタカナ発音ガイドと併用してください。";
    }
  }
  if("speechSynthesis" in window){
    detectVoices();
    window.speechSynthesis.onvoiceschanged = detectVoices;
  } else {
    detectVoices();
  }

  function speakRu(text){
    if(!("speechSynthesis" in window)) return;
    try{
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "ru-RU";
      if(ruVoice) u.voice = ruVoice;
      u.rate = speechRate;
      window.speechSynthesis.speak(u);
    }catch(e){}
  }

  // Speed toggle
  document.querySelectorAll(".speed-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".speed-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      speechRate = parseFloat(btn.dataset.rate || "1.0");
    });
  });

  // Tabs
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
      btn.classList.add("active");
      const target = document.getElementById(btn.dataset.tab);
      if(target) target.classList.add("active");
    });
  });

  // Render Alphabet
  const alphaEl = document.getElementById("alpha-grid");
  if(alphaEl){
    ALPHABET.forEach(([glyph, rom, kata, ex]) => {
      const card = document.createElement("button");
      card.type = "button";
      card.className = "alpha-card";
      card.innerHTML =
        '<div class="alpha-top"><span class="alpha-glyph">'+glyph+'</span><span class="alpha-rom">'+rom+'</span></div>'+
        '<div class="alpha-kata">'+kata+'</div>'+
        '<div class="alpha-ex">'+ex+'</div>';
      const exWord = ex.split(" ")[0];
      card.addEventListener("click", () => speakRu(glyph.split(" ")[0] + ", " + exWord));
      alphaEl.appendChild(card);
    });
  }

  // Render Phrases
  const phraseEl = document.getElementById("phrase-list");
  function renderPhrases(cat){
    if(!phraseEl) return;
    phraseEl.innerHTML = "";
    PHRASES.filter(p => cat === "all" || p.cat === cat).forEach(p => {
      const div = document.createElement("div");
      div.className = "phrase-card";
      div.innerHTML =
        '<div><div class="phrase-ru">'+p.ru+'</div>'+
        '<div class="phrase-kata">'+p.kata+'</div>'+
        '<div class="phrase-rom">'+p.rom+'</div></div>'+
        '<div class="phrase-ja">'+p.ja+'</div>'+
        '<button type="button" class="speak-btn">🔊 発音を聞く</button>';
      div.querySelector(".speak-btn").addEventListener("click", () => speakRu(p.ru));
      phraseEl.appendChild(div);
    });
  }
  renderPhrases("all");
  document.querySelectorAll(".cat-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".cat-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      renderPhrases(btn.dataset.cat);
    });
  });

  // Quiz
  let quizMode = "phrase";
  let quizItems = [];
  let qIdx = 0;
  let score = 0;
  let answered = false;

  function shuffle(arr){
    const a = arr.slice();
    for(let i=a.length-1;i>0;i--){
      const j = Math.floor(Math.random()*(i+1));
      [a[i],a[j]] = [a[j],a[i]];
    }
    return a;
  }

  function startQuiz(mode){
    quizMode = mode || quizMode;
    score = 0; qIdx = 0; answered = false;
    if(quizMode === "alpha"){
      const pool = ALPHABET.filter(a => a[0][0] !== "Ъ" && a[0][0] !== "Ь");
      quizItems = shuffle(pool).slice(0, 10).map(item => {
        const distractors = shuffle(pool.filter(x => x[0] !== item[0])).slice(0, 3).map(x => x[2] + " (" + x[1] + ")");
        const ans = item[2] + " (" + item[1] + ")";
        return {q: item[0], speak: item[3].split(" ")[0], sub: "このキリル文字の読み方はどれですか？", ans, opts: shuffle([ans, ...distractors]), explain: item[0] + " = " + ans + " / 例: " + item[3]};
      });
    } else {
      quizItems = shuffle(PHRASES).slice(0, 10).map(item => {
        const distractors = shuffle(PHRASES.filter(x => x.ru !== item.ru)).slice(0, 3).map(x => x.ja);
        return {q: item.ru, speak: item.ru, sub: item.kata + "（意味を選んでください）", ans: item.ja, opts: shuffle([item.ja, ...distractors]), explain: item.ru + " ＝ " + item.ja};
      });
    }
    renderQuestion();
  }

  function renderQuestion(){
    const qWrap = document.getElementById("quiz-stage");
    if(!qWrap) return;
    if(qIdx >= quizItems.length){
      const msg = score >= 8 ? "素晴らしい結果です！無料体験レッスンで実際に声に出して練習してみましょう。" :
                  score >= 5 ? "順調です！何度か繰り返すとさらに定着します。" :
                  "まずはキリル文字や基本フレーズを聞きながらもう一度挑戦してみましょう。";
      qWrap.innerHTML =
        '<div class="quiz-prompt"><div class="quiz-q">結果：'+score+' / '+quizItems.length+' 問正解</div>'+
        '<p class="quiz-sub">'+msg+'</p>'+
        '<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:12px">'+
        '<button type="button" class="btn" id="quiz-restart">もう一度挑戦する</button>'+
        '<a class="btn sec" href="#trial-form">無料体験レッスンを申し込む</a></div></div>';
      document.getElementById("quiz-restart").addEventListener("click", () => startQuiz(quizMode));
      return;
    }
    answered = false;
    const cur = quizItems[qIdx];
    qWrap.innerHTML =
      '<div class="quiz-meta"><span>第 '+(qIdx+1)+' 問 / '+quizItems.length+' 問</span><span>現在のスコア：'+score+' 点</span></div>'+
      '<div class="quiz-prompt"><div class="quiz-q">'+cur.q+'</div><p class="quiz-sub">'+cur.sub+'</p>'+
      '<button type="button" class="speak-btn" id="quiz-speak">🔊 音声を聞く</button></div>'+
      '<div class="quiz-opts" id="quiz-opts"></div>'+
      '<div class="quiz-fb" id="quiz-fb"></div>'+
      '<button type="button" class="btn" id="quiz-next" style="display:none">次の問題へ →</button>';
    document.getElementById("quiz-speak").addEventListener("click", () => speakRu(cur.speak));
    const optsEl = document.getElementById("quiz-opts");
    const fbEl = document.getElementById("quiz-fb");
    const nextBtn = document.getElementById("quiz-next");
    cur.opts.forEach(opt => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "quiz-opt";
      b.textContent = opt;
      b.addEventListener("click", () => {
        if(answered) return;
        answered = true;
        optsEl.querySelectorAll("button").forEach(x => {
          x.disabled = true;
          if(x.textContent === cur.ans) x.classList.add("correct");
        });
        if(opt === cur.ans){
          score++;
          fbEl.style.color = "var(--ok)";
          fbEl.textContent = "⭕ 正解です！ " + cur.explain;
        } else {
          b.classList.add("wrong");
          fbEl.style.color = "var(--err)";
          fbEl.textContent = "✕ 不正解です。正解：「" + cur.ans + "」";
        }
        nextBtn.style.display = "inline-flex";
      });
      optsEl.appendChild(b);
    });
    nextBtn.addEventListener("click", () => { qIdx++; renderQuestion(); });
  }

  document.querySelectorAll("[data-qmode]").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-qmode]").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      startQuiz(btn.dataset.qmode);
    });
  });
  startQuiz("phrase");
})();
"""


def _shell(B, path, title, desc, body, noindex=False, extra_ld=None):
    canonical = B.url(path)
    ogimg = B.url("/assets/og.png")
    robots = "noindex,follow" if noindex else B.ROBOTS_INDEX
    ld = extra_ld or [{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "description": desc,
        "url": canonical,
        "inLanguage": "ja",
        "publisher": {"@type": "Organization", "name": "Outpost Times", "url": B.url("/")},
    }]
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Outpost Times</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ja" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
{B.icon_links()}
<meta property="og:type" content="website">
<meta property="og:locale" content="ja_JP">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Outpost Times">
<meta property="og:image" content="{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{JA_CSS}</style>
{B.ga_snippet()}{B.adsense_snippet()}
</head>
<body>
<header>
  <div class="w">
    <a class="brand" href="{B.href(PAGE_PATH)}">🇷🇺 ロシア語オンライン学習 · Outpost Times</a>
    <nav>
      <a href="#trainer">ロシア語トレーナー</a>
      <a href="#trial-form">無料体験レッスン</a>
      <a href="{B.href('/en/japan/')}">Japan Hub (EN)</a>
      <a href="{B.href('/ru/japan/')}">Япония (RU)</a>
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <p>© Outpost Times · <a href="{B.href('/en/privacy/')}">Privacy Policy</a> · <a href="{B.href('/en/about/')}">About</a> · <a href="{B.href('/en/japan/')}">Japan Guide (EN)</a></p>
</footer>
</body>
</html>"""


def build(B, date="2027-01-01"):
    title = "ロシア語トレーナー＆オンライン無料体験レッスン（ネイティブ講師）"
    desc = "日本人向けロシア語入門ページ。キリル文字33文字の発音・基本フレーズ30選（音声付き）・クイズで今すぐ練習でき、ロシア語ネイティブ講師によるオンライン無料体験レッスンにもお申し込みいただけます。"

    next_url = B.url(THANKS_PATH)
    mailto_href = f"mailto:{LEADS_EMAIL}?subject=%E3%83%AD%E3%82%B7%E3%82%A2%E8%AA%9E%E7%84%A1%E6%96%99%E4%BD%93%E9%A8%93%E3%83%AC%E3%83%83%E3%82%B9%E3%83%B3%E3%81%AE%E3%81%8A%E7%94%B3%E3%81%97%E8%BE%BC%E3%81%BF"

    body = f"""
<section class="hero">
  <span class="badge">初心者歓迎・ブラウザで今すぐ練習</span>
  <h1>ゼロから始めるロシア語：インタラクティブ練習トレーナー＆オンライン無料体験レッスン</h1>
  <p>ロシア語は、文字（キリル文字）の読み方さえ覚えてしまえば、発音のルールが比較的規則的で学びやすい言語です。仕事や国際ビジネス、中央アジア・東欧への旅行、文学・クラシック音楽・バレエの理解など、ロシア語を学ぶことで広がる世界はたくさんあります。</p>
  <p>まずは下の無料トレーナーでキリル文字と基本フレーズ30選を音声付きで試してみてください。「実際に話してみたい」「発音を見てもらいたい」という方は、ロシア語ネイティブ講師によるオンライン無料体験レッスンをお試しいただけます。</p>
  <div class="cta-row">
    <a class="btn" href="#trainer">今すぐトレーナーを試す</a>
    <a class="btn sec" href="#trial-form">無料体験レッスンに申し込む</a>
  </div>
</section>

<section class="why-grid" aria-label="ロシア語を学ぶメリット">
  <div class="why-card">
    <h3>1. 意外と読みやすいキリル文字</h3>
    <p>全33文字のうち、A・K・M・O・Tなどは英語とほぼ同じ音です。1週間ほどで看板やメニューが読めるようになります。</p>
  </div>
  <div class="why-card">
    <h3>2. ビジネスと旅行で広がる選択肢</h3>
    <p>ロシアだけでなく、カザフスタン・ウズベキスタン・ジョージア・アルメニアなど広い地域で通じる実用的な言語です。</p>
  </div>
  <div class="why-card">
    <h3>3. オンラインで気軽に継続</h3>
    <p>ご自宅からオンラインで受講できるため、忙しい方でも自分のペースで発音と会話を身につけられます。</p>
  </div>
</section>

<section class="section-box" id="trainer">
  <h2>ロシア語インタラクティブ・トレーナー（無料）</h2>
  <p class="sub">キリル文字33文字・基本フレーズ30選・10問クイズをブラウザ上ですぐに練習できます（音声再生はブラウザのロシア語読み上げ機能を使用します）。</p>

  <div class="tts-bar">
    <span class="tts-status" id="tts-status">音声機能を確認しています…</span>
    <div class="speed-toggle">
      <span>再生速度：</span>
      <button type="button" class="speed-btn active" data-rate="1.0">標準 (1.0x)</button>
      <button type="button" class="speed-btn" data-rate="0.7">ゆっくり (0.7x)</button>
    </div>
  </div>

  <div class="tabs" role="tablist">
    <button type="button" class="tab-btn active" data-tab="tab-alpha">1. キリル文字（33文字）</button>
    <button type="button" class="tab-btn" data-tab="tab-phrases">2. 基本フレーズ30選</button>
    <button type="button" class="tab-btn" data-tab="tab-quiz">3. クイッククイズ（10問）</button>
  </div>

  <div class="tab-panel active" id="tab-alpha">
    <p class="sub">各カードをクリックすると、文字と単語例をロシア語で読み上げます。</p>
    <div class="alpha-grid" id="alpha-grid"></div>
  </div>

  <div class="tab-panel" id="tab-phrases">
    <div class="cat-filter">
      <button type="button" class="cat-btn active" data-cat="all">すべて（30）</button>
      <button type="button" class="cat-btn" data-cat="greet">挨拶・基本（8）</button>
      <button type="button" class="cat-btn" data-cat="intro">自己紹介・会話（7）</button>
      <button type="button" class="cat-btn" data-cat="travel">旅行・買い物（8）</button>
      <button type="button" class="cat-btn" data-cat="biz">ビジネス・丁寧（7）</button>
    </div>
    <div class="phrase-list" id="phrase-list"></div>
  </div>

  <div class="tab-panel" id="tab-quiz">
    <div class="quiz-box">
      <div class="quiz-controls">
        <button type="button" class="cat-btn active" data-qmode="phrase">基本フレーズクイズ（10問）</button>
        <button type="button" class="cat-btn" data-qmode="alpha">キリル文字読みクイズ（10問）</button>
      </div>
      <div id="quiz-stage"></div>
    </div>
  </div>
</section>

<section class="section-box" id="trial-form">
  <h2>オンライン無料体験レッスンのお申し込み</h2>
  <p class="sub">ロシア語ネイティブ講師によるオンライン無料体験レッスンをご案内しております。全くの初心者の方も大歓迎です。下記フォームよりご希望をお送りください。折り返しメールにて日程をご連絡いたします。</p>

  <form class="form-grid" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
    <input type="hidden" name="_subject" value="Outpost Times Japan: 無料体験レッスン申込 (Russian Lesson Trial)">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_captcha" value="true">
    <input type="hidden" name="_next" value="{E(next_url)}">
    <p class="hp"><label>Leave blank<input name="_honey" tabindex="-1" autocomplete="off"></label></p>

    <label class="fld">
      <span>お名前（必須）</span>
      <input type="text" name="name" required autocomplete="name" placeholder="例：山田 太郎">
    </label>

    <label class="fld">
      <span>メールアドレス（必須）</span>
      <input type="email" name="email" required autocomplete="email" placeholder="example@email.com">
    </label>

    <label class="fld">
      <span>現在のロシア語レベル（必須）</span>
      <select name="level" required>
        <option value="全くの初心者（キリル文字から）">全くの初心者（キリル文字から学びたい）</option>
        <option value="文字・挨拶を少し知っている">文字や簡単な挨拶を少し知っている</option>
        <option value="初級（基礎文法を学習中）">初級（基礎文法・簡単な会話を学習中）</option>
        <option value="中級以上（会話・ビジネス練習）">中級以上（会話力・ビジネス表現を伸ばしたい）</option>
      </select>
    </label>

    <label class="fld">
      <span>学習の目的（必須）</span>
      <select name="goal" required>
        <option value="旅行・日常会話">旅行・日常会話を楽しみたい</option>
        <option value="ビジネス・仕事">仕事・ビジネスで使いたい</option>
        <option value="文化・趣味">文学・音楽・文化・趣味として学びたい</option>
        <option value="その他">その他</option>
      </select>
    </label>

    <label class="fld">
      <span>ご希望の曜日・時間帯（日本時間）やご質問</span>
      <textarea name="message" placeholder="例：平日の夜20時以降、または土曜日の午前中を希望します。英語での補足説明があると嬉しいです。"></textarea>
    </label>

    <label class="chk">
      <input type="checkbox" name="consent" value="yes" required>
      <span>ご入力いただいた情報は、無料体験レッスンの日程調整およびご返信のみに使用することに同意します（<a href="{B.href('/en/privacy/')}">プライバシーポリシー</a>）。</span>
    </label>

    <div>
      <button type="submit" class="btn">無料体験レッスンを申し込む</button>
    </div>
  </form>

  <div class="note-box">
    フォーム送信がうまくいかない場合は、メールでも直接お申し込みいただけます：<a href="{mailto_href}">{LEADS_EMAIL}</a>
  </div>
</section>
<script>{TRAINER_JS}</script>
"""

    B.write(PAGE_PATH, _shell(B, PAGE_PATH, title, desc, body, noindex=False))

    thanks_title = "お申し込みありがとうございます"
    thanks_desc = "ロシア語オンライン無料体験レッスンのお申し込みを受け付けました。"
    thanks_body = f"""
<section class="hero">
  <span class="badge">送信完了</span>
  <h1>お申し込みありがとうございます</h1>
  <p>ロシア語オンライン無料体験レッスンのお申し込みを受け付けました。内容を確認のうえ、ご入力いただいたメールアドレス宛に日程のご案内をお送りいたします。</p>
  <p>しばらく経っても返信が届かない場合は、迷惑メールフォルダをご確認いただくか、<a href="{mailto_href}">{LEADS_EMAIL}</a> まで直接ご連絡ください。</p>
  <div class="cta-row">
    <a class="btn" href="{B.href(PAGE_PATH)}">ロシア語トレーナーに戻る</a>
    <a class="btn sec" href="{B.href('/en/japan/')}">Outpost Times Japan へ</a>
  </div>
</section>
"""
    B.write(THANKS_PATH, _shell(B, THANKS_PATH, thanks_title, thanks_desc, thanks_body, noindex=True))
    return [(PAGE_PATH, date)]
