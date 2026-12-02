# -*- coding: utf-8 -*-
"""Resolve the 40 Set 19 Collab groups against our champion data."""
import json

GROUPS = {
1:["Taric","Camille","Ezreal","Senna","Tibbers","Dr. Mundo"],
2:["Gnar","Camille","Nasus","Yuumi","Shyvana"],
3:["Kennen","Sett","Karthus","Bard","Evelynn","Twisted Fate"],
4:["Lillia","Karthus","Camille","Braum","Aurora"],
5:["Taric","Kayn","Renata Glasc","Bard","Shyvana"],
6:["Gnar","Kennen","Gragas","Amumu","Aurora"],
7:["Kayn","Varus","Karthus","Illaoi","Tibbers","Graves"],
8:["Elise","Kayn","Karthus","Malzahar","Jhin"],
9:["Sett","Yunara","Qiyana","Braum","Xayah"],
10:["Kennen","Gnar","Ezreal","Renata Glasc","Evelynn","Locke"],
11:["Kayn","Yunara","Nasus","Senna","Evelynn","Nunu & Willump"],
12:["Gnar","Yunara","Gragas","Qiyana","Syndra","Vladimir"],
13:["Varus","Zoe","Nasus","Bard","Draven"],
14:["Elise","Gnar","Gragas","Qiyana","Ezreal","Jinx"],
15:["Katarina","Lux","Renekton","K'Sante","Evelynn","Rell"],
16:["Lillia","Illaoi","Renata Glasc","Briar","Mel"],
17:["Katarina","Zoe","Gragas","Malzahar","Garen"],
18:["Lillia","Sett","Renata Glasc","Draven","Jinx","Vi"],
19:["Lillia","Ezreal","Renekton","Malzahar","Jinx","Zeri"],
20:["Katarina","Yunara","Renekton","Draven","Ahri"],
21:["Katarina","Taric","Karthus","Galio","Xayah"],
22:["Sett","Zoe","Renata Glasc","Senna","Tibbers","Rell"],
23:["Yunara","Zoe","Illaoi","K'Sante","Jhin"],
24:["Varus","Lux","Renekton","Braum","Garen"],
25:["Sett","Gragas","Karthus","Briar","Yuumi"],
26:["Lillia","Lux","Qiyana","Bard","Yorick"],
27:["Elise","Gragas","Renata Glasc","Draven","Graves"],
28:["Gnar","Taric","Illaoi","Malzahar","Ahri"],
29:["Katarina","Varus","Illaoi","Senna","Tibbers","Twisted Fate"],
30:["Elise","Zoe","Nasus","Braum","Yone"],
31:["Taric","Varus","Qiyana","Briar","Vayne","Miss Fortune"],
32:["Lillia","Yunara","Ezreal","Galio","Garen"],
33:["Gnar","Gragas","Renekton","K'Sante","Mel"],
34:["Kennen","Karthus","Renekton","Draven","Yone"],
35:["Sett","Varus","Nasus","Malzahar","Aurora"],
36:["Kennen","Zoe","Lux","Galio","Evelynn","Dr. Mundo"],
37:["Katarina","Lillia","Karthus","Syndra","Jinx","Nunu & Willump"],
38:["Kayn","Renata Glasc","Renekton","Braum","Evelynn","Dr. Mundo"],
39:["Zoe","Camille","Illaoi","Bard","Xayah"],
40:["Elise","Karthus","Qiyana","K'Sante","Ahri"],
}

d = json.load(open('set19_full.json', encoding='utf-8'))
champs = {c['name']: c for c in d['champions']}

groups_out = []
need_portraits = set()
unresolved = set()
for gid, names in GROUPS.items():
    units = []
    for n in names:
        c = champs.get(n)
        if c:
            units.append({"name": n, "cost": c['cost'], "traits": c['traits'], "carry": bool(c.get('carry'))})
            need_portraits.add(n)
        else:
            units.append({"name": n, "cost": None, "traits": [], "carry": False})
            unresolved.add(n)
    # group "shape": cost curve + trait tallies to hint at a direction
    from collections import Counter
    tcount = Counter()
    for u in units:
        for t in u['traits']:
            tcount[t] += 1
    top_traits = [{"name": t, "n": n} for t, n in tcount.most_common() if n >= 2]
    groups_out.append({"id": gid, "units": units, "topTraits": top_traits})

portraits = {n: champs[n].get('portrait') for n in need_portraits if champs[n].get('portrait')}

print("groups:", len(groups_out))
print("resolved champs (w/ portrait):", len(portraits))
print("UNRESOLVED (not in our 93, letter-badge fallback):", sorted(unresolved))

out = {"set": 19, "groups": groups_out, "portraits": portraits,
       "costColors": {1:"#8a9a8d",2:"#3fae6a",3:"#2f8fd4",4:"#a06fe0",5:"#e0b23f",6:"#e07b53",7:"#e0556f"}}
json.dump(out, open('collab_page.json', 'w'), separators=(',', ':'))
import os
print("json size: %.2f MB" % (os.path.getsize('collab_page.json')/1e6))