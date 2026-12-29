"""Еталон для test/natal.test.ts: місця, час народження й карти — з нинішньої програми (natal_core.py).

Запуск із кореня репозиторію:  python web/test/make_natal_reference.py web/test/natal-reference.json 400 40
"""
import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import natal_core as nc
random.seed(11); C=nc._cities(); by={}
[by.setdefault(c['cc'],[]).append(c) for c in C]
near=[c for cc in('UA','PL','RO','BY','MD','RU','LT','FR','GB','NL','SE','US') for c in by[cc]]
def when(a,b): return datetime(a,1,1)+timedelta(minutes=random.randrange(int((datetime(b,1,1)-datetime(a,1,1)).total_seconds()//60)))
times=[]
for i in range(int(sys.argv[2])):
    c=random.choice(near if i%4 else C); t=when(1850,2045) if i%3 else when(1910,1950); r=nc.resolve_time(c,t)
    times.append([C.index(c),t.strftime('%Y-%m-%d'),t.strftime('%H:%M'),r.status,None if r.offset is None else int(r.offset.total_seconds()),r.tz_name,r.source,r.approximate,[int(x.total_seconds()) for x in r.fold_offsets] if r.fold_offsets else None, r.note or '', bool(nc.old_style_warning(c,t))])
folds=[]
for z in random.sample(nc.all_timezones(),200)+['Europe/Kyiv','Europe/Moscow','Europe/London']:
    tz=nc.ZoneInfo(z)
    for y in random.sample(range(1890,2045),25):
        t=datetime(y,1,1); prev=None
        for k in range(366):
            o=(t+timedelta(days=k)).replace(tzinfo=tz).utcoffset()
            if prev is not None and o!=prev:
                for h in range(-6,30):
                    m=t+timedelta(days=k-1,hours=h,minutes=30); folds.append([z,m.strftime('%Y-%m-%dT%H:%M'),nc.local_time_status(m,z),*[int(x.total_seconds()) for x in nc.fold_offsets(m,z)]])
            prev=o
random.shuffle(folds)
N = int(sys.argv[2])
charts=[]
P=[a for _,a in nc.PLANET_ATTRS]+['descendant','imum_coeli']
for i in range(int(sys.argv[3])):
    c=random.choice(near if i%2 else C); lat,lng=c['lat'],c['lng']
    if i%25==0: lat=random.choice([-1,1])*random.uniform(66,85)
    t=when(1900,2040); hs=random.choice('PPPKAWRC')
    s,a,_=nc.build_chart('x',t,lat,lng,'Etc/UTC',house_system=hs,utc_offset=timedelta(0),draw=False)
    m=nc.minor_aspects(s)
    charts.append(dict(utc=t.strftime('%Y-%m-%dT%H:%M'),lat=lat,lng=lng,hs=hs,points={p:[getattr(s,p).abs_pos,getattr(s,p).sign,nc.HOUSE_NUM[getattr(s,p).house],bool(getattr(s,p).retrograde),getattr(s,p).speed] for p in P},
      cusps=[getattr(s,f'{h}_house').abs_pos for h in nc.HOUSE_ATTRS],major=[[x.p1_name,x.aspect,x.p2_name,abs(x.orbit),x.aspect_movement] for x in a],minor=[[x.p1_name,x.aspect,x.p2_name,abs(x.orbit)] for x in m]))
coords=["49.5535, 25.5948","49,5535 25,5948","49,5535, 25,5948","49°33′13″N 25°35′41″E","N 49 33 13 E 25 35 41","пн 49 33 сх 25 35","-33.86 151.2","33°51′S 151°12′E","49 33 13 25 35 41","95 10","10 190","49 75 N 25 10 E","","abc","49.5","50.45;30.52","−33,9 18,4","49°33.5'N, 25°35.7'E","зх 74 пн 40.7"]
cr=[]
for x in coords:
    try: cr.append([x,*nc.parse_coordinates(x)])
    except ValueError as e: cr.append([x,str(e)])
q=["Київ","київ","Kyiv","льв","Lviv","Одеса","Тернопіль","san","нью-йорк","London","Харьков","ob","x","Івано","Сан-Франциско","rom","Wien"]
search=[[x,[C.index(c) for c in nc.search_cities(x)]] for x in q]
cust=[]
for _ in range(N // 10):
    c=random.choice(near); la,lo=round(c['lat']+random.uniform(-1.5,1.5),4),round(c['lng']+random.uniform(-2,2),4); p=nc.custom_place(la,lo); d='%04d-07-0%d'%(random.randrange(1900,1950),random.randrange(1,9)); r=nc.resolve_time(p,datetime.fromisoformat(d+'T12:00'))
    cust.append([la,lo,p['near_name'],p['near_km'],p['cc'],p['rule_name'],nc.tz_for(la,lo),d,None if r.offset is None else int(r.offset.total_seconds()),r.source])
json.dump(dict(zones=[z for z in nc.all_timezones() if z != 'localtime'],times=times,folds=folds[:N * 2],charts=charts,coords=cr,search=search,custom=cust),open(sys.argv[1],'w'),ensure_ascii=False, separators=(',', ':'))
print(len(times),len(folds),len(charts))
