"""India guides, part A: moving from India to Russia, student visa, medical universities (checked 1 January 2027)."""
from ._mk import mk

C = "india"
D = "2027-01-01"

SRC_EVISA = ("Consular Department, MFA of Russia: unified electronic visa", "https://electronic-visa.kdmid.ru/")
SRC_VISARUN = ("Visarun: Russia visa for Indians 2027, e-visa and consular fees (updated 27 Dec 2026)", "https://visarun.ai/blog/russia-visa-for-indians-2026")
SRC_VED = ("Vedomosti: Indian ambassador on the rise in Indian students and workers in Russia (12 Oct 2026)", "https://www.vedomosti.ru/politics/news/2026/10/12/1236442-posol-indii-soobschil")
SRC_BS = ("Business Standard: Putin signs law ratifying India-Russia temporary employment agreement (14 Oct 2026)", "https://www.business-standard.com/economy/news/putin-signs-law-ratifying-india-russia-temporary-employment-agreement-126101400472_1.html")
SRC_DOMCLICK = ("Izvestia: Domclick on long-term rent in large Russian cities, second half of 2026 (24 Dec 2026)", "https://iz.ru/2225115/2026-12-24/domklik-proanaliziroval-izmeneniia-tcen-na-arendu-v-rossii")
SRC_NMC = ("NMC rules for MBBS in Russia, FMGL 2021 summary (updated with the NMC December 2026 notice)", "https://mbbsexpert.in/nmc-rules-mbbs-in-russia/")
SRC_REG = ("Kommersant: migration registration of foreigners, deadlines and arrival notice", "https://www.kommersant.ru/doc/9227442")

GROUPS = [
    (("Переезд, учёба и работа", "Moving, study and work"), [
        "moving-from-india-to-russia-2027",
        "russia-student-visa-for-indians-2027",
        "indian-students-russian-medical-universities-2027",
        "russia-work-permit-for-indian-workers-2027",
    ]),
    (("Деньги, жизнь и проверка фактов", "Money, daily life and fact-checks"), [
        "send-money-between-india-and-russia-2027",
        "cost-of-living-moscow-vs-st-petersburg-2027",
        "bhagi-in-russia-800000-rubles-maternity-capital",
    ]),
]

ARTICLES = [
    mk(
        "moving-from-india-to-russia-2027", C, "guide",
        [SRC_EVISA, SRC_VISARUN, SRC_VED, SRC_BS, SRC_DOMCLICK, SRC_REG],
        (
            "Переезд из Индии в Россию в 2027 году: визы, электронная виза, учёба, работа, регистрация, жильё и банк",
            "Практический гид для граждан Индии о переезде в Россию в 2027 году: единая электронная виза и консульские визы, учёба и работа, миграционный учёт за 7 рабочих дней, аренда в Москве и Санкт-Петербурге, банк и SIM-карта.",
            "переезд из Индии в Россию, виза в Россию для индийцев, электронная виза Россия Индия, учёба в России для индийцев, работа в России для индийцев",
            [
                "Гражданам Индии для въезда в Россию нужна виза: безвизового режима нет, и визы по прибытии тоже нет. Короткую туристическую, частную или деловую поездку чаще всего закрывает единая электронная виза. Учёба, работа и любое длительное проживание оформляются обычной визой через консульство или визовый центр. Ниже — порядок шагов на январь 2027 года и ссылки на более подробные материалы раздела.",
                "## Какая виза нужна",
                "Единая электронная виза оформляется онлайн на официальном сайте Консульского департамента МИД России. По данным, сверенным в декабре 2026 года, она однократная, действует 120 дней с даты выдачи, а находиться по ней можно до 30 дней со дня въезда. Рассмотрение занимает не более 4 календарных дней. Подать заявление можно не раньше чем за 86 дней и не позже чем за 4 дня до въезда. Въезжать и выезжать нужно через пункты пропуска из утверждённого списка, в том числе аэропорты Москвы, Пулково в Санкт-Петербурге, Казань, Сочи и Екатеринбург.",
                "Электронная виза не подходит для учёбы и работы. Для них нужна учебная или рабочая виза, а основание обычно даёт приглашение: от университета или от работодателя. Подробности — в гидах [учебная виза в Россию для индийцев](/ru/india/russia-student-visa-for-indians-2027/) и [разрешение на работу в России для граждан Индии](/ru/india/russia-work-permit-for-indian-workers-2027/).",
                "| Вариант | Для чего | Срок |",
                "| --- | --- | --- |",
                "| Единая электронная виза | Туризм, частная или деловая поездка, мероприятия | До 30 дней пребывания, виза действует 120 дней с выдачи |",
                "| Консульская туристическая виза | Поездка дольше или с несколькими въездами | По визе, оформленной в визовом центре |",
                "| Учебная виза | Очное обучение | На срок учёбы, продлевается |",
                "| Рабочая виза | Работа по трудовому договору | По разрешению на работу и договору |",
                "По сводке визового центра от 13 октября 2026 года стандартная однократная туристическая виза в Индии стоила 10 510 рупий с сервисным сбором, многократная — 26 030 рупий. Электронную визу в декабре 2026 года оценивали примерно в 52 доллара США, точную сумму показывает страница оплаты. Перед подачей сверяйте тариф на официальном сайте.",
                "## Учёба и работа: что изменилось к 2027 году",
                "12 октября 2026 года посол Индии в России Винай Кумар сообщил, что число индийских студентов в России выросло с 25 000 до 40 000, а число работников — с 10 000 примерно до 100 000. В тот же день президент России подписал закон о ратификации соглашения с Индией о временной трудовой деятельности граждан. По соглашению работать можно по трудовому договору или договору оказания услуг по законам принимающей страны, и нужно соответствующее разрешение. Исключение — студенты очной формы, которые работают в свободное от учёбы время. Оплата и условия труда иностранцев не должны быть хуже, чем у граждан страны за такую же работу.",
                "Если цель — медицина, отдельно проверьте правила Национальной медицинской комиссии Индии: см. [индийские студенты в медицинских вузах России](/ru/india/indian-students-russian-medical-universities-2027/).",
                "## Регистрация после приезда",
                "Иностранец должен встать на миграционный учёт по месту пребывания. Уведомление о прибытии подаётся в течение 7 рабочих дней. Если вы живёте в гостинице, её администрация обычно оформляет учёт сама. Если снимаете квартиру, уведомление подаёт принимающая сторона — собственник или арендодатель. Сохраните отрывную часть уведомления: её спрашивают при продлении визы, оформлении документов и иногда в банке.",
                "## Сколько стоит жильё",
                "По данным аналитического центра «Домклик» за второе полугодие 2026 года, опубликованным 24 декабря 2026 года, средняя долгосрочная аренда однокомнатной квартиры или студии составляла 60,1 тыс. рублей в месяц в Москве и 37 тыс. рублей в Санкт-Петербурге. За полгода ставка в Москве снизилась на 0,2%, в Санкт-Петербурге выросла на 1,1%. Это средние по рынку, а не цена конкретной квартиры. Разбор бюджета — в материале [стоимость жизни в Москве и Санкт-Петербурге](/ru/india/cost-of-living-moscow-vs-st-petersburg-2027/).",
                "## Банк, SIM-карта и переводы",
                "Для банковского счёта и SIM-карты обычно нужны паспорт, миграционная карта и документ о постановке на миграционный учёт. Требования отличаются у разных банков и операторов, поэтому уточняйте список в отделении. Переводы между Индией и Россией зависят от банков-корреспондентов и санкционных ограничений: заранее спросите свой банк, принимает ли он такой платёж, и не пользуйтесь неофициальными схемами. Подробнее — [как переводить деньги между Индией и Россией](/ru/india/send-money-between-india-and-russia-2027/).",
                "## Чего не обещают официальные правила",
                "В конце декабря 2026 года в сети разошлось видео блогера Bhagi о том, что Россия платит 800 000 рублей тем, кто женится на россиянке. Это неверное описание материнского капитала. Разбор — в [проверке утверждения Bhagi in Russia](/ru/india/bhagi-in-russia-800000-rubles-maternity-capital/). Для первых фраз есть [тренажёр русского языка для индийцев](/hi/russian-lessons/).",
                "## Короткий порядок действий",
                "- Определите цель поездки: туризм, учёба или работа. От неё зависит тип визы.",
                "- Для короткой поездки оформите электронную визу на официальном сайте, для учёбы или работы дождитесь приглашения и оформите консульскую визу.",
                "- После въезда проверьте, что миграционный учёт оформлен в течение 7 рабочих дней.",
                "- Заложите аренду по свежим средним ставкам и отдельно депозит, который просит арендодатель.",
                "- Откройте местный счёт и SIM-карту уже с документами об учёте.",
            ],
            [
                ("Нужна ли гражданам Индии виза в Россию?", "Да. Безвизового въезда и визы по прибытии для граждан Индии нет. Для короткой туристической, частной или деловой поездки подходит единая электронная виза, для учёбы и работы нужна консульская виза."),
                ("Сколько можно находиться по электронной визе?", "Электронные визы, выданные с 23 августа 2025 года, действуют 120 дней с даты выдачи, а пребывание — до 30 дней со дня въезда. Виза однократная."),
                ("За сколько дней нужно встать на миграционный учёт?", "Уведомление о прибытии подаётся в течение 7 рабочих дней. Гостиница обычно делает это сама, при аренде квартиры — принимающая сторона."),
                ("Сколько стоит аренда в Москве и Санкт-Петербурге?", "По данным «Домклик» за второе полугодие 2026 года, однокомнатная квартира или студия в среднем стоила 60,1 тыс. рублей в месяц в Москве и 37 тыс. рублей в Санкт-Петербурге."),
            ],
        ),
        (
            "Moving from India to Russia in 2027: visas, e-visa, study, work, registration, housing and banking",
            "A practical 2027 guide for Indian citizens moving to Russia: the unified e-visa and consular visas, study and work routes, migration registration within 7 working days, rent in Moscow and St Petersburg, bank accounts and SIM cards.",
            "moving from India to Russia, Russia visa for Indians, Russia e-visa for Indians, study in Russia for Indian students, work in Russia for Indians",
            [
                "Indian citizens need a visa to enter Russia. There is no visa-free entry and no visa on arrival. A short tourist, private or business trip is usually covered by the unified electronic visa. Study, work and any longer stay need a regular visa issued through a consulate or visa centre. This guide sets out the order of steps as of January 2027 and points to the detailed pages in the India section.",
                "## Which visa you need",
                "The unified e-visa is issued online on the official site of the Consular Department of the Russian Foreign Ministry. As checked in December 2026, it is single-entry, valid for 120 days from the date of issue, and allows a stay of up to 30 days from the day of entry. Processing takes no more than 4 calendar days. You can apply no earlier than 86 days and no later than 4 days before entry. Entry and exit must be through checkpoints on the approved list, which includes Moscow airports, Pulkovo in St Petersburg, Kazan, Sochi and Yekaterinburg.",
                "The e-visa does not cover study or work. Those need a student or work visa, usually based on an invitation from a university or an employer. See [Russian student visa for Indians](/en/india/russia-student-visa-for-indians-2027/) and [Russia work permit for Indian workers](/en/india/russia-work-permit-for-indian-workers-2027/).",
                "| Option | Purpose | Stay |",
                "| --- | --- | --- |",
                "| Unified e-visa | Tourism, private or business visit, events | Up to 30 days; visa valid 120 days from issue |",
                "| Consular tourist visa | Longer trip or more than one entry | As stated on the visa issued via the visa centre |",
                "| Student visa | Full-time study | For the study period, extendable |",
                "| Work visa | Employment under a contract | Tied to the work permit and contract |",
                "A visa-centre schedule dated 13 October 2026 listed a standard single-entry tourist visa in India at INR 10,510 including the service fee, and a multiple-entry tourist visa at INR 26,030. In December 2026 the e-visa was quoted at about USD 52, with the exact amount shown at payment. Check the current fee on the official site before you apply.",
                "## Study and work: what changed by 2027",
                "On 12 October 2026, India's ambassador to Russia, Vinay Kumar, said the number of Indian students in Russia had risen from 25,000 to 40,000, and the number of workers from 10,000 to about 100,000. The same day, the Russian president signed the law ratifying an agreement with India on temporary employment of each other's citizens. Under it, temporary work is based on an employment or service contract under the host country's law, and a corresponding permit is required. Full-time students working in their free time are an exception. Pay and other conditions for foreign workers must not be less favourable than for citizens doing similar work.",
                "If the goal is medicine, check the National Medical Commission rules separately: see [Indian students in Russian medical universities](/en/india/indian-students-russian-medical-universities-2027/).",
                "## Registration after arrival",
                "A foreigner must be placed on migration registration at the place of stay. The arrival notice is filed within 7 working days. A hotel usually registers its guests. If you rent a flat, the host — the owner or landlord — files the notice. Keep the tear-off part of the notice: it is asked for when extending a visa, arranging documents and sometimes at a bank.",
                "## What housing costs",
                "Domclick analysts, reported on 24 December 2026, put average long-term rent for a one-room flat or studio in the second half of 2026 at 60,100 rubles a month in Moscow and 37,000 rubles in St Petersburg. Over the half-year the Moscow rate fell 0.2% and the St Petersburg rate rose 1.1%. These are market averages, not the price of a specific flat. A fuller budget is in [cost of living in Moscow vs St Petersburg](/en/india/cost-of-living-moscow-vs-st-petersburg-2027/).",
                "## Bank, SIM card and transfers",
                "A bank account and a SIM card usually require a passport, a migration card and proof of migration registration. Requirements differ by bank and operator, so confirm the list at the branch. Transfers between India and Russia depend on correspondent banks and sanctions restrictions. Ask your bank in advance whether it will handle the payment, and avoid unofficial channels. Details: [sending money between India and Russia](/en/india/send-money-between-india-and-russia-2027/).",
                "## What the official rules do not promise",
                "In late December 2026 a video by the blogger Bhagi claimed that Russia pays 800,000 rubles to people who marry a Russian woman. That misdescribes maternity capital. See the [fact-check of the Bhagi in Russia claim](/en/india/bhagi-in-russia-800000-rubles-maternity-capital/). For first phrases, use the [basic Russian trainer for Indians](/hi/russian-lessons/).",
                "## Short checklist",
                "- Decide the purpose: tourism, study or work. The visa type follows from it.",
                "- For a short trip, apply for the e-visa on the official site. For study or work, wait for the invitation and apply for a consular visa.",
                "- After entry, make sure migration registration is done within 7 working days.",
                "- Budget rent from the latest average rates, plus any deposit the landlord asks for.",
                "- Open a local account and get a SIM card once you have the registration papers.",
            ],
            [
                ("Do Indian citizens need a visa for Russia?", "Yes. There is no visa-free entry and no visa on arrival for Indian citizens. A short tourist, private or business trip can use the unified e-visa. Study and work need a consular visa."),
                ("How long can I stay on a Russia e-visa?", "E-visas issued since 23 August 2025 are valid for 120 days from issue and allow a stay of up to 30 days from entry. The e-visa is single-entry."),
                ("How soon must a foreigner register in Russia?", "The arrival notice for migration registration is filed within 7 working days. Hotels usually do this for guests; for a rented flat, the host files it."),
                ("What is the average rent in Moscow and St Petersburg?", "Domclick figures for the second half of 2026 put a one-room flat or studio at 60,100 rubles a month in Moscow and 37,000 rubles in St Petersburg."),
            ],
        ),
        date=D,
    ),
]
