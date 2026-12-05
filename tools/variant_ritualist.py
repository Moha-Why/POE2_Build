import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_prismatic as bp
TREE=[5257, 60692, 5703, 34168, 13895, 61112, 10265, 28044, 13407, 53150, 53265, 57204, 39369, 36085, 38537, 13542, 56265, 17548, 32301, 12611, 4709, 50912, 60034, 23764, 56493, 28992]
ASC_R=[36365,17058,34785,3223,7068,11776,37046,58149,62804]
VENTOR_3 = """Rarity: UNIQUE
Ventor's Gamble
Gold Ring
Implicits: 1
10% increased Rarity of Items found
+62 to maximum Life
+13 to Spirit
8% reduced Rarity of Items found
+33% to Fire Resistance
+31% to Cold Resistance
-37% to Lightning Resistance
"""
HELM = """Rarity: RARE
Storm Crown
Gladiatorial Helm
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
+165 to maximum Life
90% increased Armour and Evasion
+500 to Accuracy Rating
32% increased Critical Hit Chance
+40% to Cold Resistance
+33 to Intelligence
"""
def items_r():
    it = [x for x in bp.items() if x[0] != 'Helmet']
    it.append(('Helmet', HELM)); it.append(('Ring 3', VENTOR_3))
    return it
def run(name, asc, itemfn, cls, cfg_extra=None, targets=TREE):
    cfg=dict(bp.CONFIG); cfg.update(cfg_extra or {})
    out=bp.SCR+f'/builds/var_{name}.xml'
    t,spec=bp.make(out, targets=targets, asc=asc, itemfn=itemfn, config=cfg, extra=cls)
    r=bp.run(out,'0','')
    keys=('TotalDPS','Life ','TotalEHP','Spirit','SpiritUnreserved','FireResist','ColdResist','LightningResist','ChaosResist','Str ','Dex ','Int ','ReqInt','ReqDex','LightningMaximumHitTaken','PhysicalMaximumHitTaken','MH.CritChance','Speed','EnergyShield','Evasion','Armour')
    print('==',name,'tree',len(t)-1)
    print('  '+' | '.join(l.split()[0]+'='+l.split()[1] for l in r.splitlines() if l.startswith(keys)))
amazon=dict(ascendClassName='Amazon', ascendClassId=1, ascendancyInternalId='Huntress1')
ritual=dict(ascendClassName='Ritualist', ascendClassId=3, ascendancyInternalId='Huntress3')
noOW={'conditionEnemyHasOpenWeakness':False,'conditionOpenWeaknessEnemyPresence':False}
run('amazon_peak', bp.ASC, bp.items, amazon)
run('amazon_noOW', bp.ASC, bp.items, amazon, noOW)
run('ritualist', ASC_R, items_r, ritual, noOW)
