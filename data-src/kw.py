import json,urllib.request,urllib.parse,time
seeds=['юар виза','юар внж','кейптаун аптеки','кейптаун безопасность','кейптаун аренда','кейптаун цены','юар банк открыть счет','юар сим карта','юар медицинская страховка','кейптаун врачи русскоговорящие','кейптаун школы','кейптаун детский сад','юар водительские права','юар аренда авто','юар load shedding','кейптаун погода по месяцам','юар сафари','крюгер парк','винные туры кейптаун','garden route','посольство россии юар','консульство россии кейптаун','русская церковь кейптаун','русские магазины кейптаун','юар работа для русских','юар налоги','юар открыть компанию','юар купить недвижимость','юар digital nomad виза','рейсы москва кейптаун','перелет в юар из дубая','юар переезд','йоханнесбург безопасность','кейптаун что посмотреть','юар деньги карты перевод','юар обмен валюты','юар esim','кейптаун транспорт uber','юар ПМЖ','кейптаун районы для жизни']
out={}
for s in seeds:
    u='https://suggestqueries.google.com/complete/search?client=firefox&hl=ru&gl=za&q='+urllib.parse.quote(s)
    try: r=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf8','ignore'))[1]
    except Exception as e: r=[]
    out[s]=r; time.sleep(0.4)
json.dump(out,open('kw.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in out.values()), len({x for v in out.values() for x in v}))
for s in seeds[:6]: print(s,'->',out[s][:6])
