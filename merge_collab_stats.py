# -*- coding: utf-8 -*-
"""Merge MetaTFT PBE Collab stats into our 40-group notebook dataset."""
import json, re, sys
sys.path.insert(0, '.')
from build_collab_data import GROUPS  # our 40 groups (1..40 -> [names])

raw = json.load(open('collab_stats_raw.json', encoding='utf-8'))
full = json.load(open('set19_full.json', encoding='utf-8'))

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

# our champ lookup by normalized name + by exact apiName
champ_by_norm = {norm(c['name']): c for c in full['champions']}
api_map = {c['apiName']: c['name'] for c in full['champions'] if c.get('apiName')}
# variant skin tags MetaTFT appends to some collab apiNames
VARIANTS = ('truedamage', 'indie', 'kda', 'pentakill', 'heartsteel', 'hyperpop')

# resolve a MetaTFT apiName -> our display name.
# Live apiNames are inconsistent: DA_19_Ahri, DA_Nunu19, DA_Seraphine19_Indie,
# DA_Akali_TrueDamage19, DA_Elise19 (we store it as TFT19_Elise). Combine a direct
# apiName map (covers most) with string-munging for the variant/mismatch cases.
def resolve(api):
    if api in api_map:
        return api_map[api]
    core = re.sub(r'^DA_', '', api)
    core = re.sub(r'(?<![A-Za-z])19(?![0-9])', '', core).strip('_')  # strip set token anywhere
    n = norm(core)
    for v in VARIANTS:
        n = n.replace(v, '')
    c = champ_by_norm.get(n)
    if c:
        return c['name']
    # prefix match (e.g. "nunu" -> "Nunu & Willump")
    for cn, cc in champ_by_norm.items():
        if len(n) >= 4 and (cn.startswith(n) or n.startswith(cn)):
            return cc['name']
    # first underscore-segment (e.g. "Akali_TrueDamage" -> "Akali")
    head = norm(re.split('_', core)[0])
    if head in champ_by_norm:
        return champ_by_norm[head]['name']
    return core  # fall back to core label

# map each MetaTFT group to our group id by comparing the collab champion set
our_sets = {gid: frozenset(norm(n) for n in names) for gid, names in GROUPS.items()}
def match_group(mt_units):
    s = frozenset(norm(resolve(u)) for u in mt_units)
    for gid, os_ in our_sets.items():
        if s == os_:
            return gid
    # fallback: best overlap
    best, bgid = 0, None
    for gid, os_ in our_sets.items():
        ov = len(s & os_)
        if ov > best:
            best, bgid = ov, gid
    return bgid

# tier from active.avg ranking across the 40
avgs = sorted([g['active']['avg'] for g in raw['groups'] if g.get('active')])
def tier_for(avg):
    if avg is None: return '?'
    rank = sum(1 for a in avgs if a < avg)   # how many are better (lower)
    p = rank / max(1, len(avgs))
    return 'S' if p < 0.10 else 'A' if p < 0.30 else 'B' if p < 0.60 else 'C' if p < 0.85 else 'D'

def rnd(x, n=2):
    return None if x is None else round(x, n)

meta_by_group = {}
unmatched = []
for g in raw['groups']:
    gid = match_group(g['units'])
    if gid is None:
        unmatched.append(g['collab_group']); continue
    act = g.get('active') or {}
    def bp(m):
        b = next((x for x in g.get('breakpoints', []) if x.get('min_units') == m), None)
        if not b: return None
        c = b.get('count') or 0
        return {"avg": rnd(b.get('avg')), "games": c,
                "winPct": rnd(100*b['wins']/c, 1) if c else None,
                "top4Pct": rnd(100*b['top_4s']/c, 1) if c else None}
    # units played -> resolve names; capture 3-Collab (tier 1) splits
    ups = []
    for u in g.get('units_played', []):
        t1 = (u.get('tiers') or {}).get('1') or {}
        ups.append({"name": resolve(u['unit']), "collab": bool(u['collab']),
                    "freq": rnd(u.get('frequency'), 3), "avg": rnd(u.get('avg')),
                    "c3": t1.get('count'), "avg3": rnd(t1.get('avg'))})
    b3 = bp(3); b3games = b3['games'] if b3 else None
    support = [{"name": u['name'], "freq": u['freq'], "avg": u['avg']}
               for u in ups if not u['collab']][:8]   # the comp pieces you add
    # most-played 3-Collab core: this group's OWN champions (exclude universal Sona),
    # ranked by how often they appear in 3-Collab games
    own = set(norm(resolve(x)) for x in g['units'])
    own_collab = sorted([u for u in ups if u['collab'] and norm(u['name']) in own],
                        key=lambda u: -(u.get('c3') or 0))
    core3 = [{"name": u['name'],
              "freq3": rnd(u['c3']/b3games, 2) if (u.get('c3') and b3games) else None,
              "avg3": u.get('avg3')} for u in own_collab[:3]]
    meta_by_group[gid] = {
        "avp": rnd(act.get('avg')), "games": act.get('count'),
        "freq": rnd(act.get('frequency'), 4),
        "bp3": b3, "bp5": bp(5),
        "tier": tier_for(act.get('avg')),
        "support": support, "core3": core3,
    }

print("matched groups:", len(meta_by_group), "/ 40")
if unmatched: print("UNMATCHED:", unmatched)

# merge into collab_page.json
page = json.load(open('collab_page.json', encoding='utf-8'))
# ensure portraits exist for support/collab units we now reference
champ_by_name = {c['name']: c for c in full['champions']}
for gid, m in meta_by_group.items():
    for u in m['support'] + m['core3']:
        c = champ_by_name.get(u['name'])
        if c and c.get('portrait') and u['name'] not in page['portraits']:
            page['portraits'][u['name']] = c['portrait']
for g in page['groups']:
    g['meta'] = meta_by_group.get(g['id'])

_q = str(raw.get('queue_id'))
_qlabel = "PBE" if _q.upper() == "PBE" else "Live Ranked"
page['metaInfo'] = {"patch": raw['resolved_patch'].get('patch'),
                    "bpatch": raw['resolved_patch'].get('b_patch_version'),
                    "queue": _qlabel, "updated": raw.get('updated'),
                    "source": f"MetaTFT Collab Variations ({_qlabel}, last 3 days)"}
json.dump(page, open('collab_page.json', 'w'), separators=(',', ':'))
import os
print("merged. json size: %.2f MB" % (os.path.getsize('collab_page.json')/1e6))
# sanity: show a couple
for gid in (1, 23, 32):
    m = meta_by_group.get(gid)
    nm = ', '.join(GROUPS[gid])
    print(f"\nGroup {gid} [{nm}]  tier {m['tier']}  AVP {m['avp']} ({m['games']}g)")
    print("  3-Collab:", m['bp3'], "| 5-Collab:", m['bp5'])
    print("  core 3-Collab:", ', '.join(f"{u['name']}({int(u['freq3']*100)}% 3col,{u['avg3']})" for u in m['core3']))
    print("  support:", ', '.join(f"{u['name']}({int(u['freq']*100)}%,{u['avg']})" for u in m['support'][:6]))
