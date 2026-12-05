import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from treelib import *
from mkbuild import gem, write

from paths import WORK, TOOLS, POB_SRC, LUAJIT, LUA_CPATH
SCR = WORK
START = 50459          # Ranger/Huntress start
ASC_START = 41736      # Amazon

# --- passive tree -----------------------------------------------------------
TARGETS = [28992, 31433, 5257, 60692, 5703, 36479, 34168, 39050, 13895, 61112, 10265, 28044, 13407,
           22811, 38895, 53150, 53265, 57204, 32683, 39369, 36085, 38537, 19104, 13542, 35031]
ASC = [ASC_START, 35033, 55796, 43095, 35187, 46071, 9294, 2702, 3065]

def tree(targets=TARGETS):
    t = prune(steiner(START, targets), START, set(targets))
    return t

# --- items ------------------------------------------------------------------
SPEAR = """Rarity: RARE
Storm Pike
Flying Spear
Quality: 20
Sockets: S S
Rune: Perfect Storm Rune
Rune: Perfect Storm Rune
Implicits: 1
30% increased Projectile Speed with this Weapon
Adds 82 to 128 Fire Damage
Adds 66 to 104 Cold Damage
Adds 6 to 196 Lightning Damage
+4.5% to Critical Hit Chance
22% increased Attack Speed
+3 to Level of all Projectile Skills
"""

SACRED_FLAME = """Rarity: UNIQUE
Sacred Flame
Shrine Sceptre
Implicits: 1
Grants Skill: Level 20 Purity of Fire
Gain 50% of Damage as Extra Fire Damage
Allies in your Presence Regenerate 2% of their Maximum Life per second
Allies in your Presence Gain 25% of Damage as Extra Fire Damage
Enemies in your Presence Resist Elemental Damage based on their Lowest Resistance
"""

DORYANI = """Rarity: UNIQUE
Doryani's Prototype
Scale Mail
Quality: 20
Sockets: S S
Rune: Perfect Body Rune
Rune: Perfect Body Rune
Implicits: 0
90% increased Armour and Evasion
+75 to maximum Life
+100% of Armour also applies to Lightning Damage
Enemies in your Presence have Lightning Resistance equal to yours
Lightning Resistance does not affect Lightning damage taken
"""

GLIMPSE = """Rarity: UNIQUE
Glimpse of Chaos
Tribal Mask
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
Can be modified while Corrupted
+120 to maximum Life
+100 to maximum Mana
+25% to Fire Resistance
+25% to Cold Resistance
-28% to Lightning Resistance
Chaos Resistance is zero
"""

RONDEL = """Rarity: UNIQUE
Rondel of Fragility
Lunar Amulet
Implicits: 1
+25 to maximum Energy Shield
25% increased Skill Speed
25% increased Critical Hit Chance
-30% to all Elemental Resistances
40% increased Damage
"""

VENTOR_1 = """Rarity: UNIQUE
Ventor's Gamble
Gold Ring
Implicits: 1
10% increased Rarity of Items found
+65 to maximum Life
+14 to Spirit
10% reduced Rarity of Items found
+35% to Fire Resistance
+30% to Cold Resistance
-38% to Lightning Resistance
"""

VENTOR_2 = """Rarity: UNIQUE
Ventor's Gamble
Gold Ring
Implicits: 1
10% increased Rarity of Items found
+60 to maximum Life
+12 to Spirit
5% reduced Rarity of Items found
+30% to Fire Resistance
+35% to Cold Resistance
-36% to Lightning Resistance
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
+40% to Cold Resistance
Leech 9.5% of Physical Attack Damage as Life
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
+40% to Fire Resistance
+40% to Cold Resistance
+33 to Intelligence
+30 to Dexterity
"""

BELT = """Rarity: RARE
Stormband
Plate Belt
Implicits: 1
+160 to Armour
+160 to maximum Life
+43% to Fire Resistance
+42% to Cold Resistance
+35 to Strength
26 Life Regeneration per second
"""

LIFE_FLASK = """Rarity: MAGIC
Ultimate Life Flask
Quality: 20
Implicits: 0
"""
MANA_FLASK = """Rarity: MAGIC
Ultimate Mana Flask
Quality: 20
Implicits: 0
"""

def items():
    return [
        ('Weapon 1', SPEAR), ('Weapon 2', SACRED_FLAME), ('Body Armour', DORYANI), ('Helmet', GLIMPSE),
        ('Amulet', RONDEL), ('Ring 1', VENTOR_1), ('Ring 2', VENTOR_2), ('Gloves', GLOVES), ('Boots', BOOTS),
        ('Belt', BELT), ('Flask 1', LIFE_FLASK), ('Flask 2', MANA_FLASK),
    ]

# --- skills -----------------------------------------------------------------
def skills(buff='Trinity'):
    g = [
        dict(label='Lightning Spear - main', fulldps=True, gems=[
            gem('Lightning Spear'), gem("Garukhan's Resolve", 1, 0), gem('Elemental Armament II', 1, 0),
            gem('Rising Tempest', 1, 0), gem('Close Combat II', 1, 0), gem('Deliberation', 1, 0)]),
        dict(label='Glacial Lance - cold (Rising Tempest / Trinity)', gems=[
            gem('Glacial Lance'), gem('Elemental Focus', 1, 0), gem('Inexorable Critical I', 1, 0),
            gem('Overextend', 1, 0), gem('Supercritical', 1, 0), gem('Rapid Attacks I', 1, 0)]),
        dict(label='Explosive Spear - fire (Rising Tempest / Trinity)', gems=[
            gem('Explosive Spear'), gem('Heightened Accuracy I', 1, 0), gem('Pinpoint Critical', 1, 0)]),
        dict(label='Herald of Thunder', gems=[gem('Herald of Thunder')]),
        dict(label='Herald of Ice', gems=[gem('Herald of Ice')]),
    ]
    if buff:
        g.append(dict(label=buff, gems=[gem(buff)]))
    return g

def skills_full():
    g = skills('Trinity')
    g.append(dict(label='Elemental Conflux', gems=[gem('Elemental Conflux')]))
    return g

CONFIG = {
    'enemyIsBoss': 'Pinnacle',
    'conditionEnemyShocked': True, 'conditionShockedEnemyRecently': True,
    'conditionEnemyChilled': True, 'conditionChilledEnemyRecently': True,
    'conditionEnemyIgnited': True, 'conditionIgnitedEnemyRecently': True,
    'conditionUsingFlask': True, 'conditionCritRecently': True,
    'conditionEnemyInPresence': True,
    'conditionEnemyHasOpenWeakness': True, 'conditionOpenWeaknessEnemyPresence': True,
    'risingTempestLightning': True, 'risingTempestCold': True, 'risingTempestFire': True,
    'configResonanceCount': 300,
}

def make(path, targets=TARGETS, asc=ASC, level=95, extra=None, skillfn=None, itemfn=items, config=CONFIG, attr_pick=None):
    skillfn = skillfn or (lambda: skills_full())
    t = tree(targets)
    attrs = [n for n in t if N[n].get('isAttribute')]
    def default_pick(i, n, total=len(attrs)):
        return 'int' if i < 9 else ('dex' if i < 27 else 'str')
    pick = attr_pick or default_pick
    attr = {'str': [], 'dex': [], 'int': []}
    for i, n in enumerate(sorted(attrs)):
        attr[pick(i, n)].append(n)
    spec = dict(level=level, className='Huntress', ascendClassName='Amazon', title='Prismatic Doryani Amazon',
                classInternalId=8, ascendClassId=1, ascendancyInternalId='Huntress1',
                nodes=sorted(t | set(asc)), attr=attr, items=itemfn(), skills=skillfn(), config=config)
    if extra: spec.update(extra)
    write(spec, path)
    return t, spec

def run(path, group='0', mode=''):
    cmd = (f'cd {POB_SRC} && LUA_CPATH="{LUA_CPATH}" POB_WORK="{WORK}" timeout 600 '
           f'{LUAJIT} {TOOLS}/pob_headless.lua {path} {group} {mode}')
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return r.stdout + ('\nSTDERR:' + r.stderr[-3000:] if r.returncode else '')

if __name__ == '__main__':
    out = SCR + '/builds/prismatic_v1.xml'
    os.makedirs(SCR + '/builds', exist_ok=True)
    t, spec = make(out)
    print('tree points', len(t) - 1, 'attr nodes', sum(len(v) for v in spec['attr'].values()))
    print(run(out, '0', 'groups'))
