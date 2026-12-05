import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_prismatic as bp
from mkbuild import gem
BASE=['Elemental Armament II','Close Combat II','Concentrated Area','Rising Tempest','Ferocity']
CANDS=['Elemental Focus','Pinpoint Critical','Supercritical','Deliberation','Momentum','Inhibitor','Overextend','Elemental Armament I','Hourglass','Brutality I','Fork','Chain I','Pierce I','Elemental Armament III','Heightened Accuracy I','Inexorable Critical I','Arakaali\'s Lust','Blindside','Rapid Attacks I','Exploit Weakness','Bloodlust','Culmination I','Ambush','Rakiata\'s Flow','Garukhan\'s Resolve','Uul-Netol\'s Embrace','Xoph\'s Pyre','Esh\'s Radiance','Tul\'s Stillness','Vruun\'s Inevitability','Execute I','Close Combat I','Longshot II','Cadence','Embitter','Unerring Power','Rigwald\'s Ferocity']
def mk(sups):
    def skills():
        return [dict(label='LS', fulldps=True, gems=[gem('Lightning Spear')]+[gem(x,1,0) for x in sups])]
    return skills
groups=[('base',BASE)]
for i,b in enumerate(BASE):
    groups.append((f'-{b}', [x for x in BASE if x!=b]))
# swap-in candidates replacing Concentrated Area (weakest guess) one by one -> evaluate as 6th slot instead
for c in CANDS:
    groups.append((f'+{c}', BASE+[c]))
import subprocess
def skills_all():
    out=[]
    for name,sups in groups:
        try:
            out.append(dict(label=name, gems=[gem('Lightning Spear')]+[gem(x,1,0) for x in sups]))
        except KeyError as e:
            print('skip',name,e)
    return out
cfg=dict(bp.CONFIG); cfg.update({'risingTempestLightning':True,'risingTempestCold':True,'risingTempestFire':True})
out=bp.SCR+'/builds/cmp_sup.xml'
bp.make(out, skillfn=skills_all, config=cfg)
res=bp.run(out,'0','groups')
lines=[l for l in res.splitlines() if l.startswith('[group')]
names=[n for n,_ in groups]
base=None
for i,l in enumerate(lines):
    if i>=len(names): break
    dps=float(l.split('TotalDPS=')[1].split()[0])
    if i==0: base=dps
    print(f"{names[i]:32} {dps:12.0f} {dps/base:6.3f}")
