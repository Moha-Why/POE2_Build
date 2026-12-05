import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_final as bf, build_prismatic as bp
from mkbuild import gem
RARE_SCEPTRE = """Rarity: RARE
Ember Rod
Shrine Sceptre
Implicits: 1
Grants Skill: Level 20 Purity of Fire
"""
SPEAR_BUDGET = """Rarity: RARE
Storm Pike
Flying Spear
Quality: 20
Sockets: S S
Rune: Perfect Storm Rune
Rune: Perfect Storm Rune
Implicits: 1
30% increased Projectile Speed with this Weapon
Adds 3 to 140 Lightning Damage
Adds 45 to 70 Fire Damage
+3.6% to Critical Hit Chance
18% increased Attack Speed
+2 to Level of all Projectile Skills
"""
def items1():
    L=[]
    for slot,txt in bf.items(spear=SPEAR_BUDGET):
        if slot=='Weapon 2': txt=RARE_SCEPTRE
        L.append((slot,txt))
    return L
def skills1():
    g=bf.skills()
    g[0]['gems']=[gem('Lightning Spear'), gem('Elemental Focus',1,0), gem('Elemental Armament II',1,0), gem('Rising Tempest',1,0), gem('Deliberation',1,0), gem("Oisin's Oath",1,0)]
    g[1]['gems']=[gem('Glacial Lance'), gem('Inexorable Critical I',1,0), gem('Close Combat II',1,0), gem('Supercritical',1,0), gem('Rapid Attacks I',1,0)]
    return g
notes = bf.NOTES.replace('PRISMATIC DORYANI RITUALIST (PoE2 0.5.5)', 'PRISMATIC DORYANI RITUALIST - STAGE 1 (before Sacred Flame / Garukhan\'s Resolve)') + '\nSTAGE 1: rare Shrine Sceptre (Spirit only), Elemental Focus instead of Garukhan\'s Resolve, cheaper spear. Only lightning is at -200%; fire/cold hit normal resistances until you get Sacred Flame.\n'
out=bf.SCR+'/builds/stage1.xml'
t,spec,v,r,ni,nd=bf.solve_attrs(out, itemfn=items1, skillfn=skills1, notes=notes, title='Prismatic Doryani Ritualist - Stage 1')
print('\n'.join(l for l in r.splitlines() if l.startswith(('TotalDPS','Life ','TotalEHP','Spirit','LightningResist','ManaPerSecondCost','ManaLeechRate','Int ','ReqInt','Dex ','ReqDex','Str ','ReqStr'))))
