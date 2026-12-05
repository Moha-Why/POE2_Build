"""Prismatic Doryani Ritualist - final build generator."""
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from treelib import *
from mkbuild import gem, write
import build_prismatic as bp

SCR = bp.SCR
START = 50459
ASC = [36365, 17058, 34785, 3223, 7068, 11776, 37046, 58149, 62804]   # Ritualist
TARGETS = [5257, 60692, 5703, 34168, 61112, 10265, 28044, 13407, 53150, 53265, 57204, 39369, 36085,
           38537, 13542, 56265, 17548, 32301, 4709, 50912, 60034, 23764, 56493, 28992, 12611, 62984, 65393]

SPEAR = bp.SPEAR
SACRED_FLAME = bp.SACRED_FLAME
DORYANI = bp.DORYANI
RONDEL = bp.RONDEL

VENTOR = ["""Rarity: UNIQUE
Ventor's Gamble
Gold Ring
Implicits: 1
10% increased Rarity of Items found
+{life} to maximum Life
+{spirit} to Spirit
10% reduced Rarity of Items found
+{fire}% to Fire Resistance
+{cold}% to Cold Resistance
{light}% to Lightning Resistance
""".format(**v) for v in (dict(life=65, spirit=14, fire=35, cold=30, light=-34),
                           dict(life=60, spirit=12, fire=28, cold=35, light=-31),
                           dict(life=55, spirit=15, fire=30, cold=27, light=-29))]

HELM = """Rarity: RARE
Storm Crown
Gladiatorial Helm
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
+165 to maximum Life
90% increased Armour and Evasion
+480 to Accuracy Rating
32% increased Critical Hit Chance
+40% to Cold Resistance
+34 to Intelligence
"""

GLOVES = """Rarity: RARE
Doom Grip
Blacksteel Gauntlets
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
+135 to maximum Life
Adds 27 to 41 Fire damage to Attacks
Adds 2 to 66 Lightning damage to Attacks
15% increased Attack Speed
+38% to Fire Resistance
Leech 8.5% of Physical Attack Damage as Mana
"""

BOOTS = """Rarity: RARE
Gale Stride
Blacksteel Sabatons
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
35% increased Movement Speed
+135 to maximum Life
90% increased Armour and Evasion
+40% to Cold Resistance
+33 to Intelligence
+30 to Dexterity
"""

BELT = """Rarity: RARE
Stormband
Plate Belt
Implicits: 2
+160 to Armour
Has 2 Charm Slots
+160 to maximum Life
+43% to Fire Resistance
+35 to Strength
+25% to Chaos Resistance
26 Life Regeneration per second
"""

LIFE_FLASK = bp.LIFE_FLASK
MANA_FLASK = bp.MANA_FLASK

BLACK_CAT = """Rarity: UNIQUE
The Black Cat
Grounding Charm
Implicits: 0
Used when you become Shocked
15% increased Duration
Lightning Damage of Enemies Hitting you is Unlucky during effect
"""

THAWING = """Rarity: MAGIC
Thawing Charm
Quality: 20
Implicits: 0
"""

def items(helm=HELM, gloves=GLOVES, boots=BOOTS, belt=BELT, amulet=RONDEL, spear=SPEAR):
    return [
        ('Weapon 1', spear), ('Weapon 2', SACRED_FLAME), ('Body Armour', DORYANI), ('Helmet', helm),
        ('Amulet', amulet), ('Ring 1', VENTOR[0]), ('Ring 2', VENTOR[1]), ('Ring 3', VENTOR[2]),
        ('Gloves', gloves), ('Boots', boots), ('Belt', belt),
        ('Flask 1', LIFE_FLASK), ('Flask 2', MANA_FLASK), ('Charm 1', BLACK_CAT), ('Charm 2', THAWING),
    ]

def skills(trinity_level=20, conflux_level=20):
    return [
        dict(label='Lightning Spear - main (map + boss)', fulldps=True, gems=[
            gem('Lightning Spear'), gem("Garukhan's Resolve", 1, 0), gem('Elemental Armament II', 1, 0),
            gem('Rising Tempest', 1, 0), gem('Deliberation', 1, 0), gem("Oisin's Oath", 1, 0)]),
        dict(label='Glacial Lance - cold hit for Rising Tempest / Trinity, boss weave', gems=[
            gem('Glacial Lance'), gem('Elemental Focus', 1, 0), gem('Inexorable Critical I', 1, 0),
            gem('Close Combat II', 1, 0), gem('Supercritical', 1, 0), gem('Rapid Attacks I', 1, 0)]),
        dict(label='Explosive Spear - fire hit for Rising Tempest / Trinity', gems=[
            gem('Explosive Spear'), gem('Heightened Accuracy I', 1, 0), gem('Pinpoint Critical', 1, 0)]),
        dict(label='Herald of Thunder', gems=[gem('Herald of Thunder')]),
        dict(label='Herald of Ice', gems=[gem('Herald of Ice')]),
        dict(label='Trinity', gems=[gem('Trinity', trinity_level)]),
        dict(label='Elemental Conflux', gems=[gem('Elemental Conflux', conflux_level)]),
    ]

CONFIG = dict(bp.CONFIG)
CONFIG.update({'conditionEnemyHasOpenWeakness': False, 'conditionOpenWeaknessEnemyPresence': False})

CLS = dict(ascendClassName='Ritualist', ascendClassId=3, ascendancyInternalId='Huntress3')

def make(path, targets=TARGETS, asc=ASC, level=95, n_int=16, n_dex=20, skillfn=None, itemfn=None, config=None, title='Prismatic Doryani Ritualist', notes=''):
    t = prune(steiner(START, targets), START, set(targets))
    attrs = sorted(n for n in t if N[n].get('isAttribute'))
    attr = {'str': [], 'dex': [], 'int': []}
    for i, n in enumerate(attrs):
        attr['int' if i < n_int else ('dex' if i < n_int + n_dex else 'str')].append(n)
    spec = dict(level=level, className='Huntress', title=title, classInternalId=8,
                nodes=sorted(t | set(asc)), attr=attr, items=(itemfn or items)(), skills=(skillfn or skills)(),
                config=config or CONFIG, notes=notes, **CLS)
    write(spec, path)
    return t, spec, len(attrs)

def stats(path):
    r = bp.run(path, '0', '')
    vals = {}
    for l in r.splitlines():
        p = l.split()
        if len(p) == 2:
            try: vals[p[0]] = float(p[1])
            except ValueError: pass
    return vals, r

def solve_attrs(path, targets=TARGETS, **kw):
    n_int, n_dex = kw.pop('n_int', 16), kw.pop('n_dex', 20)
    for _ in range(6):
        t, spec, na = make(path, targets=targets, n_int=n_int, n_dex=n_dex, **kw)
        v, r = stats(path)
        di = v.get('ReqInt', 0) - v.get('Int', 0)
        dd = v.get('ReqDex', 0) - v.get('Dex', 0)
        ds = v.get('ReqStr', 0) - v.get('Str', 0)
        print(f"  attrs: int {n_int} dex {n_dex} str {na-n_int-n_dex} -> Str {v.get('Str')}/{v.get('ReqStr')} Dex {v.get('Dex')}/{v.get('ReqDex')} Int {v.get('Int')}/{v.get('ReqInt')}")
        changed = False
        if di > 0: n_int += int((di + 4.99) // 5); changed = True
        elif di < -5 and n_int > 0: n_int -= int((-di) // 5.2); changed = True
        if dd > 0: n_dex += int((dd + 4.99) // 5); changed = True
        elif dd < -5 and n_dex > 0: n_dex -= int((-dd) // 5.2); changed = True
        if n_int + n_dex > na:
            print('  WARNING: not enough attribute nodes'); break
        if not changed: break
    return t, spec, v, r, n_int, n_dex

NOTES = '''PRISMATIC DORYANI RITUALIST (PoE2 0.5.5) - Lightning Spear with every element at -200% resistance

ENGINE
- Doryani's Prototype: enemies in your Presence have Lightning Resistance equal to yours.
- Your lightning res is pushed to the -200% floor: -60 endgame +10 quest -20 (Ritualist "Reduced Resistances") -117 (3x Ventor's Gamble, x1.25 from Mystic Attunement) -37.5 (Rondel of Fragility).
- Sacred Flame (off-hand): enemies in your Presence resist ALL elemental damage based on their lowest resistance -> fire and cold also hit at -200%.
- Lightning res does not affect lightning damage you take (Doryani), so the -200% never hurts you. Fire/cold stay capped through Ventor's rolls.
- NEVER use Rakiata's Flow (inverts -200% to +200%), and penetration does nothing below 0%.

ROTATION
- Maps: Lightning Spear spam, stay close (engine only works inside your 4 m Presence).
- Bosses: Glacial Lance -> Explosive Spear -> Lightning Spear spam; re-weave GL/ES every ~3 s to keep Rising Tempest (3 elements) and Trinity affinity up.

CONFIG ASSUMPTIONS (main numbers)
- Pinnacle boss, Trinity 300 affinity, Rising Tempest 3 elements, enemy shocked/chilled/ignited, flask up.
- Corrupted Lifeforce (15% more vs Blood Boil) is NOT counted by PoB (unsupported text) - real damage is ~15% higher.
'''

if __name__ == '__main__':
    os.makedirs(SCR + '/builds', exist_ok=True)
    out = SCR + '/builds/final.xml'
    t, spec, v, r, ni, nd = solve_attrs(out, notes=NOTES)
    print('tree points', len(t) - 1)
    print('\n'.join(l for l in r.splitlines() if not l.startswith(('Loading', 'Unicode', 'Processing', 'Startup'))))
