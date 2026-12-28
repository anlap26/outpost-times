"""Serbia presidential election 27 December 2026: pre-election explainer, built so results can be added after 27 December."""
from ._mk import mk
from .guides_dec10_a import G, CHECK_RU, CHECK_EN

CRTA = ("CRTA.plus: presidential elections 2026 (candidates, how to vote, key dates)", "https://crta.plus/elections-voting-integrity/elections-2026/presidential-elections/")
CRTA_ABROAD = ("CRTA.plus: polling stations abroad for the 27 December 2026 presidential election", "https://crta.plus/updates/polling-stations-abroad-presidential-election-27-december-2026/")
RIK_LAW = ("Republic Electoral Commission: Law on the Election of the President of the Republic (English)", "https://www.rik.parlament.gov.rs/extfile/en/1647/2.%20Zakon%20o%20izboru%20predsednika%20Republike_ENG.pdf")
RIK_PAGE = ("Republic Electoral Commission (RIK): presidential elections", "https://www.rik.parlament.gov.rs/tekst/en/275/presidential-elections.php")
VREME = ("Vreme: RIK, voting abroad will take place during the day (6 Dec 2026)", "https://vreme.com/en/vesti/rik-u-inostranstvu-ce-se-glasati-danju/")
REUTERS = ("Reuters: Serbia presidential election set for December 27, 2026", "https://www.reuters.com/world/serbia-presidential-election-set-december-27-2026-11-26/")
B92 = ("B92 / Tanjug: nomination deadline for the presidential election", "https://www.b92.net/info/politika/290857/u-nedelju-u-ponoc-istice-rok-za-podnosenje-kandidatura-za-predsednicke-izbore/vest")


RIK_RESULTS = ("Republic Electoral Commission (RIK): preliminary results of the presidential election, 28 December 2026, 11:12", "https://www.rik.parlament.gov.rs/542645/rezultati/824732/")
N1_RESULTS = ("N1: preliminary RIK results, Saičić 84.75%, 28 December 2026", "https://n1info.rs/vesti/foto-predsednicki-izbori-objektivi-fotoreportera-rojtersa/")
AP_RESULTS = ("AP: Early official tally confirms student candidate Saicic won Serbia presidency, 28 December 2026", "https://www.wral.com/news/ap/99d4d-early-official-tally-confirms-student-candidate-saicic-won-serbia-presidency/")
REUTERS_WIN = ("Reuters: Serbia's Saicic wins presidential vote, 27 December 2026", "https://www.reuters.com/world/serbia-choose-president-vote-overshadowed-by-deadly-munitions-plant-explosion-2026-12-26/")
N1_ORDER = ("N1: RIK drew the ballot order of presidential candidates, 11 December 2026", "https://n1info.rs/vesti/rik-zreb-redosled-kandidata-predsednicki-izbori/")

RS_EL = G("serbia-presidential-election-27-december-2026-candidates-how-to-vote-results", "serbia",
 [RIK_RESULTS, N1_RESULTS, AP_RESULTS, REUTERS_WIN, N1_ORDER, CRTA, RIK_LAW, RIK_PAGE, CRTA_ABROAD, VREME, REUTERS, B92],
 ["serbia-presidential-election-27-december-2026", "serbia-presidential-candidates-deadline-december-2026", "serbia-public-holidays-2027", "serbia-embassies-consulates-belgrade-2026", "serbia-residence-permit-russians-2026-guide", "serbia-permanent-residence-citizenship-2026"],
 ("Выборы президента Сербии 2026: результаты — Радомир Саичич победил в первом туре",
  "Выборы президента Сербии 27 декабря 2026 года: по предварительным данным РИК Радомир Саичич победил в первом туре с 84,75% голосов. Явка 33%, второго тура не будет. Кандидаты, порядок голосования и итоги.",
  "выборы президента Сербии 2026, выборы в Сербии 27 декабря, кандидаты в президенты Сербии, Саичич Дачич Карич Михайлович, результаты выборов Сербия, второй тур 10 января Сербия, РИК Сербия, голосование за границей Сербия",
  ["Президента Сербии выбирают в воскресенье, 27 декабря 2026 года, досрочно: прежний президент Александр Вучич ушёл в отставку 27 сентября, а выборы назначил 26 ноября спикер Скупщины Александр Чупич. Ниже — кто был в бюллетене, как проходило голосование и предварительные итоги РИК. Радомир Саичич набрал больше половины голосов, поэтому второго тура 10 января 2027 года не будет.",
   "## Коротко",
   "- День голосования: воскресенье, 27 декабря 2026 года, участки работают с 7:00 до 20:00.",
   "- Президент избирается всенародно на пять лет, вся страна — один избирательный округ.",
   "- Чтобы выиграть в первом туре, нужно получить больше половины голосов избирателей, принявших участие. Иначе два лидера идут во второй тур.",
   "- Второго тура не будет: по предварительным данным РИК Радомир Саичич получил 84,75% голосов в первом туре.",
   "- Голосуют только граждане Сербии. Иностранцы с видом на жительство в выборах не участвуют.",
   "## Кандидаты и порядок в бюллетене",
   "В окончательном списке Республиканской избирательной комиссии (РИК) осталось три кандидата. Зорана Михайлович сняла кандидатуру, и комиссия зафиксировала это 11 декабря. Порядок фамилий в бюллетене РИК определила жребием в тот же день.",
   "| № в бюллетене | Кандидат | Кем выдвинут |",
   "| --- | --- | --- |",
   "| 1 | Богољуб Карич, предприниматель, Сопот | Партия «Движение Сила Сербии — БК» |",
   "| 2 | Ивица Дачич, политолог, Белград | Коалиция «Ивица Дачич — Не сдаёмся! Да здравствует Сербия!» |",
   "| 3 | Радомир Саичич, профессор университета, Белград | Группа граждан «Студенты снова побеждают!» |",
   "Сербская прогрессивная партия в выборах не участвует. Порядок в бюллетене: [N1, 11 декабря 2026](https://n1info.rs/vesti/rik-zreb-redosled-kandidata-predsednicki-izbori/).",
   "!img:rs-belgrade",
   "## Как голосуют",
   "Каждый избиратель голосует на участке, к которому он приписан по единому списку избирателей. Список закрывается 11 декабря. Участки по всей стране работают с 7:00 до 20:00. Заявку на голосование за границей или по месту временного проживания в Сербии нужно было подать до 5 декабря.",
   "- За границей РИК определила 81 участок в 39 странах для 24 545 избирателей. Голосование идёт по местному времени, поэтому в Бразилии, Канаде, Ирландии, Португалии, Великобритании и США голосуют на день раньше, 26 декабря.",
   "- Граждане, прописанные в Косове, голосуют в Вране, Рашке, Куршумлии и Тутине.",
   "- Бюллетень содержит порядковые номера кандидатов: избиратель обводит номер одного кандидата. Голосование тайное и только лично.",
   "## Тишина и ограничения",
   "Предвыборная тишина начинается в полночь с 23 на 24 декабря и длится до закрытия участков 27 декабря. Агитировать в это время нельзя.",
   "## Как считают и объявляют результаты",
   "Порядок прописан в законе о выборе президента. Избирательные комиссии на местах в течение 96 часов после закрытия участков составляют сводные отчёты и передают их в РИК. В течение 96 часов после получения всех отчётов РИК принимает и публикует общий отчёт об итогах: число избирателей, явку, недействительные бюллетени и число голосов за каждого кандидата. На общий отчёт можно подать жалобу в течение 72 часов после публикации. Президентом избирается кандидат, получивший большинство отданных голосов. Параллельный подсчёт на участках проводит и независимая организация CRTA: в выборке 500 участков и 1 000 наблюдателей, проекцию явки и результата она обещает опубликовать в ночь выборов. Это не официальные итоги.",
   "## Если нужен второй тур",
   "Если никто не набрал большинства, РИК в течение трёх дней после вступления общего отчёта в силу принимает решение о повторном голосовании, которое проходит в течение 15 дней со дня решения и обязательно в нерабочий день. Во второй тур выходят два кандидата с наибольшим числом голосов. По календарю CRTA ожидаемая дата — 10 января 2027 года, но она может сдвинуться на неделю, если на отдельных участках голосование придётся повторять.",
   "## Итоги голосования",
   "Предварительные итоги [Республиканской избирательной комиссии (РИК)](https://www.rik.parlament.gov.rs/542645/rezultati/824732/) по состоянию на 11:12 28 декабря 2026 года. Обработано 8 196 из 8 307 участков, то есть 98,7%.",
   "Радомир Саичич победил в первом туре. Второго тура не будет: чтобы победить сразу, нужно больше половины голосов избирателей, принявших участие в голосовании.",
   "Явка — 33,00%. Проголосовали 2 109 826 человек. В списке избирателей 6 448 150 человек.",
   "| Кандидат | Голосов | Доля |",
   "| --- | --- | --- |",
   "| Радомир Саичич | 1 787 767 | 84,75% |",
   "| Ивица Дачич | 179 426 | 8,51% |",
   "| Богољуб Карич | 88 344 | 4,19% |",
   "Доли указаны от всех бюллетеней в урнах, включая недействительные, как на сайте РИК. Действительных бюллетеней 2 055 537, недействительных 53 904 (2,56%).",
   "Это предварительные данные: часть участков ещё не обработана, а общий отчёт об итогах РИК публикует позже. Те же предварительные цифры РИК приводит [N1](https://n1info.rs/vesti/foto-predsednicki-izbori-objektivi-fotoreportera-rojtersa/). [AP](https://www.wral.com/news/ap/99d4d-early-official-tally-confirms-student-candidate-saicic-won-serbia-presidency/) пишет, что ранний официальный подсчёт подтвердил победу Саичича: 84,7% против 8,5% у Ивицы Дачича. [Reuters](https://www.reuters.com/world/serbia-choose-president-vote-overshadowed-by-deadly-munitions-plant-explosion-2026-12-26/) также сообщает о победе Саичича по подсчёту избирательной комиссии.",
   "## Что это значит для живущих в Сербии иностранцев",
   "Голосовать иностранцы не могут, а выборы сами по себе не меняют правила по видам на жительство, белому картону и работе полиции для иностранцев. В дни около выборов возможны митинги и перекрытия дорог в Белграде и Нови-Саде, а совпадение с праздниками может увеличить очереди: берите с собой копии документов и подтверждение записи.",
   CHECK_RU],
  [("Когда выборы президента Сербии?", "Воскресенье, 27 декабря 2026 года; участки открыты с 7:00 до 20:00."),
   ("Кто баллотировался на президентских выборах в Сербии?", "В окончательном бюллетене было три кандидата, в порядке жребия РИК: Богољуб Карич, Ивица Дачич и Радомир Саичич. Зорана Михайлович сняла кандидатуру."),
   ("Будет ли второй тур?", "Нет. По предварительным данным РИК Радомир Саичич получил 84,75% голосов и победил в первом туре. Второй тур 10 января 2027 года не нужен."),
   ("Могут ли иностранцы с ВНЖ голосовать в Сербии?", "Нет, голосуют только граждане Сербии."),
   ("Когда объявят официальные результаты?", "РИК публикует общий отчёт в течение 96 часов после получения всех сводных отчётов местных комиссий; предварительные данные появляются раньше.")]),
 ("Serbia presidential election 2026: results — Radomir Saičić wins in the first round",
  "Serbia presidential election 2026: preliminary RIK results show Radomir Saičić won in the first round with 84.75% of the vote. Turnout was 33%, and there will be no runoff. Candidates, voting rules and results.",
  "Serbia presidential election 2026, Serbia election 27 December, Serbia presidential candidates, Saičić Dačić Karić Mihajlović, Serbia election results, Serbia runoff 10 January, RIK Serbia, voting abroad Serbia",
  ["Serbia elects a president on Sunday, 27 December 2026, early: Aleksandar Vučić resigned on 27 September, and the Speaker of the National Assembly, Aleksandar Čupić, called the vote on 26 November. Below are the candidates on the ballot, how voting worked and RIK's preliminary results. Radomir Saičić won more than half the votes, so there will be no runoff on 10 January 2027.",
   "## At a glance",
   "- Election day: Sunday, 27 December 2026, polling stations open 07:00 to 20:00.",
   "- The president is elected directly for five years, with the whole country as one constituency.",
   "- To win in the first round a candidate needs more than half the votes of those who voted. Otherwise the top two go to a runoff.",
   "- There will be no runoff: on RIK's preliminary figures Radomir Saičić won 84.75% of the vote in the first round.",
   "- Only Serbian citizens vote. Foreigners with residence permits do not take part.",
   "## Candidates and ballot order",
   "The final list of the Republic Electoral Commission (RIK) has three candidates. Zorana Mihajlović withdrew, and the commission recorded that on 11 December. RIK drew the order of names on the ballot the same day.",
   "| Ballot no. | Candidate | Nominated by |",
   "| --- | --- | --- |",
   "| 1 | Bogoljub Karić, businessman, Sopot | \"Strength of Serbia Movement - BK\" |",
   "| 2 | Ivica Dačić, political scientist, Belgrade | Coalition \"Ivica Dačić - No Surrender! Long Live Serbia!\" |",
   "| 3 | Radomir Saičić, university professor, Belgrade | Citizens' group \"Students Are Winning Again!\" |",
   "The Serbian Progressive Party is not taking part. Ballot order: [N1, 11 December 2026](https://n1info.rs/vesti/rik-zreb-redosled-kandidata-predsednicki-izbori/).",
   "!img:rs-belgrade",
   "## How to vote",
   "Every voter votes at the polling station where they are entered in the unified voter register. The register closes on 11 December. Polling stations in Serbia are open 07:00 to 20:00. The deadline to ask to vote abroad or at a temporary residence in Serbia was 5 December.",
   "- Abroad, RIK set 81 polling stations in 39 countries for 24,545 voters. Voting runs on local time, so Brazil, Canada, Ireland, Portugal, the United Kingdom and the United States vote a day early, on 26 December.",
   "- Citizens registered in Kosovo vote in Vranje, Raška, Kuršumlija and Tutin.",
   "- The ballot lists the candidates with ordinal numbers, and the voter circles the number of one candidate. Voting is secret and in person.",
   "## Campaign silence",
   "Pre-election silence begins at midnight on 24 December and lasts until the polls close on 27 December. Campaigning is not allowed during it.",
   "## How votes are counted and results announced",
   "The procedure is set out in the Law on the Election of the President. Local electoral commissions compile consolidated reports within 96 hours of the polls closing and pass them to RIK. Within 96 hours of receiving all the reports, RIK adopts and publishes a General Report on the Election Results: the number of voters, turnout, invalid ballots and votes for each candidate. A complaint against the General Report can be filed within 72 hours of publication. The candidate with a majority of the votes cast is elected president. The independent organisation CRTA runs its own parallel count, with a sample of 500 polling stations and 1,000 observers, and says it will publish a projection of turnout and result on election night. That is not the official result.",
   "## If there is a runoff",
   "If no candidate has a majority, RIK decides within three days of the General Report becoming final to order repeat voting, to be held within 15 days of the decision and on a non-working day. The two candidates with the most votes take part. CRTA's calendar expects 10 January 2027, but it could move to 17 January if voting has to be repeated at individual polling stations.",
   "## The results",
   "Preliminary results from the [Republic Electoral Commission (RIK)](https://www.rik.parlament.gov.rs/542645/rezultati/824732/) as of 11:12 on 28 December 2026. 8,196 of 8,307 polling stations had been counted, or 98.7%.",
   "Radomir Saičić won in the first round. There will be no runoff: a first-round win requires more than half the votes of those who voted.",
   "Turnout was 33.00%. 2,109,826 people voted. There are 6,448,150 voters on the register.",
   "| Candidate | Votes | Share |",
   "| --- | --- | --- |",
   "| Radomir Saičić | 1,787,767 | 84.75% |",
   "| Ivica Dačić | 179,426 | 8.51% |",
   "| Bogoljub Karić | 88,344 | 4.19% |",
   "Shares are of all ballots in the boxes, including invalid ones, as on the RIK website. There were 2,055,537 valid ballots and 53,904 invalid ballots (2.56%).",
   "These figures are preliminary: some polling stations had not yet been counted, and RIK publishes its General Report later. [N1](https://n1info.rs/vesti/foto-predsednicki-izbori-objektivi-fotoreportera-rojtersa/) reports the same preliminary RIK figures. [AP](https://www.wral.com/news/ap/99d4d-early-official-tally-confirms-student-candidate-saicic-won-serbia-presidency/) says the early official tally confirmed Saičić's win, with 84.7% against 8.5% for Ivica Dačić. [Reuters](https://www.reuters.com/world/serbia-choose-president-vote-overshadowed-by-deadly-munitions-plant-explosion-2026-12-26/) also reports that Saičić won, citing the election commission count.",
   "## What it means for foreigners living in Serbia",
   "Foreigners cannot vote, and the election in itself does not change the rules on residence permits, the white card or the foreigners' police office. Rallies and road closures are possible around election day in Belgrade and Novi Sad, and the overlap with the holidays may lengthen queues: carry copies of your documents and your appointment confirmation.",
   CHECK_EN],
  [("When is Serbia's presidential election?", "Sunday, 27 December 2026; polling stations are open from 07:00 to 20:00."),
   ("Who ran for president of Serbia?", "The final ballot had three candidates, in the order drawn by RIK: Bogoljub Karić, Ivica Dačić and Radomir Saičić. Zorana Mihajlović withdrew."),
   ("Will there be a runoff?", "No. On RIK's preliminary figures Radomir Saičić won 84.75% of the vote in the first round. A runoff on 10 January 2027 is not needed."),
   ("Can foreigners with a residence permit vote in Serbia?", "No, only Serbian citizens vote."),
   ("When are the official results announced?", "RIK publishes its General Report within 96 hours of receiving all local consolidated reports; preliminary data appear earlier.")])
)

RS_EL["modified"] = "2026-12-28"
ARTICLES = [RS_EL]
IMG = {RS_EL["slug"]: "rs-assembly"}
