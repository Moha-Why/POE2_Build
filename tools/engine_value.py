import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_final as bf, build_prismatic as bp
RARE_BODY = """Rarity: RARE
Plain Hauberk
Death Mail
Quality: 20
Sockets: S S
Rune: Perfect Body Rune
Rune: Perfect Body Rune
Implicits: 0
+205 to maximum Life
105% increased Armour and Evasion
+40% to Lightning Resistance
"""
RARE_OFFHAND = """Rarity: RARE
Plain Sceptre
Shrine Sceptre
Implicits: 1
Grants Skill: Level 20 Purity of Fire
"""
RARE_RING = """Rarity: RARE
Plain Band
Gold Ring
Implicits: 1
10% increased Rarity of Items found
+110 to maximum Life
+42% to Lightning Resistance
+20% to Fire Resistance
"""
def it(body=None, off=None, rings=False):
    L=bf.items()
    out=[]
    for slot,txt in L:
        if slot=='Body Armour' and body: txt=body
        if slot=='Weapon 2' and off: txt=off
        if rings and slot.startswith('Ring'): txt=RARE_RING
        out.append((slot,txt))
    return out
cases=[('full_engine',None),('no_sacred_flame',dict(off=RARE_OFFHAND)),('no_doryani',dict(body=RARE_BODY)),('no_engine_at_all',dict(body=RARE_BODY,off=RARE_OFFHAND,rings=True))]
for name,kw in cases:
    out=bf.SCR+f'/builds/eng_{name}.xml'
    bf.make(out, n_int=13, n_dex=19, itemfn=(lambda k=kw: it(**k)) if kw else None)
    r=bp.run(out,'0','groups')
    v={}
    for l in r.splitlines():
        p=l.split()
        if len(p)==2:
            try: v[p[0]]=float(p[1])
            except: pass
    g=[l for l in r.splitlines() if l.startswith('[group 2]') or l.startswith('[group 3]')]
    print(f"== {name}: LS {v.get('TotalDPS',0)/1e6:.2f}M life {v.get('Life')} light {v.get('LightningResist')} manacost/s {v.get('ManaPerSecondCost')} recovery {v.get('ManaLeechRate',0)+v.get('ManaRegenRecovery',0):.0f}")
    for x in g: print('   ',x[:100])
