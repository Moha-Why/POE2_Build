"""Prismatic Doryani Ritualist at mirror tier: perfect rolls, level 100, 3 jewels, level 21 gems."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_final as bf, build_prismatic as bp
from mkbuild import gem

SPEAR = """Rarity: RARE
Doom Spire
Flying Spear
Quality: 20
Sockets: S S
Rune: Thane Leld's Rune of Spring
Rune: Thane Leld's Rune of Spring
Implicits: 1
35% increased Projectile Speed with this Weapon
Adds 101 to 154 Fire Damage
Adds 81 to 123 Cold Damage
Adds 12 to 234 Lightning Damage
+5% to Critical Hit Chance
28% increased Attack Speed
+4 to Level of all Projectile Skills
"""
SACRED_FLAME = """Rarity: UNIQUE
Sacred Flame
Shrine Sceptre
Implicits: 1
Grants Skill: Level 20 Purity of Fire
Gain 60% of Damage as Extra Fire Damage
Allies in your Presence Regenerate 3% of their Maximum Life per second
Allies in your Presence Gain 30% of Damage as Extra Fire Damage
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
100% increased Armour and Evasion
+80 to maximum Life
+100% of Armour also applies to Lightning Damage
Enemies in your Presence have Lightning Resistance equal to yours
Lightning Resistance does not affect Lightning damage taken
"""
RONDEL = """Rarity: UNIQUE
Rondel of Fragility
Lunar Amulet
Implicits: 1
+30 to maximum Energy Shield
30% increased Skill Speed
30% increased Critical Hit Chance
-30% to all Elemental Resistances
50% increased Damage
"""
VENTOR = """Rarity: UNIQUE
Ventor's Gamble
Gold Ring
Implicits: 1
15% increased Rarity of Items found
+80 to maximum Life
+20 to Spirit
25% increased Rarity of Items found
+40% to Fire Resistance
+40% to Cold Resistance
-40% to Lightning Resistance
"""
HELM = """Rarity: RARE
Storm Crown
Gladiatorial Helm
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
+174 to maximum Life
100% increased Armour and Evasion
+550 to Accuracy Rating
34% increased Critical Hit Chance
+45% to Cold Resistance
+36 to Intelligence
"""
GLOVES = """Rarity: RARE
Doom Grip
Blacksteel Gauntlets
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
+149 to maximum Life
Adds 29 to 45 Fire damage to Attacks
Adds 4 to 71 Lightning damage to Attacks
16% increased Attack Speed
+45% to Fire Resistance
Leech 8.9% of Physical Attack Damage as Mana
"""
BOOTS = """Rarity: RARE
Gale Stride
Blacksteel Sabatons
Quality: 20
Sockets: S
Rune: Perfect Body Rune
Implicits: 0
35% increased Movement Speed
+149 to maximum Life
100% increased Armour and Evasion
+45% to Cold Resistance
+36 to Intelligence
+36 to Dexterity
"""
BELT = """Rarity: RARE
Stormband
Plate Belt
Implicits: 2
+180 to Armour
Has 3 Charm Slots
+174 to maximum Life
+351 to Armour
+45% to Fire Resistance
+36 to Strength
+27% to Chaos Resistance
"""
JEWEL = """Rarity: RARE
Prism Shard
Emerald
Implicits: 0
25% increased Damage with Spears
24% increased Elemental Damage
16% increased Critical Hit Chance for Attacks
4% increased Attack Speed
"""
SOCKETS = [32763, 60735, 46882]

def items():
    it = [('Weapon 1', SPEAR), ('Weapon 2', SACRED_FLAME), ('Body Armour', DORYANI), ('Helmet', HELM),
          ('Amulet', RONDEL), ('Ring 1', VENTOR), ('Ring 2', VENTOR), ('Ring 3', VENTOR),
          ('Gloves', GLOVES), ('Boots', BOOTS), ('Belt', BELT),
          ('Flask 1', bf.LIFE_FLASK), ('Flask 2', bf.MANA_FLASK), ('Charm 1', bf.BLACK_CAT), ('Charm 2', bf.THAWING)]
    for s in SOCKETS:
        it.append((f'Jewel@{s}', JEWEL))
    return it

def skills():
    g = bf.skills(21, 21)
    for grp in g:
        for x in grp['gems']:
            if x['name'] in ('Lightning Spear', 'Glacial Lance', 'Explosive Spear', 'Herald of Thunder', 'Herald of Ice'):
                x['level'] = 21
    return g

TARGETS = [x for x in bf.TARGETS if x != 56493] + [60735, 46882]

if __name__ == '__main__':
    out = bf.SCR + '/builds/mirror.xml'
    notes = bf.NOTES + '''
VARIANT: MIRROR-TIER MODEL (not a real character). Perfect rolls on every item, level 100 (123 points),
three Emeralds in sockets 32763 / 60735 / 46882 (Agile Succession dropped to fit), level 21 gems.
Not modelled: desecrated/fractured mods, 60% prefix-effect jewels, Voices, anoints, corruptions.
Mana does NOT sustain at this attack speed (about 263/s cost vs 227/s recovery) - needs another fix.
'''
    t, spec, v, r, ni, nd = bf.solve_attrs(out, targets=TARGETS, itemfn=items, skillfn=skills, level=100, notes=notes,
                                           title='Prismatic Doryani Ritualist - mirror tier', n_int=10, n_dex=17)
    print('tree points', len(t) - 1)
    rr = bp.run(out, '0', 'groups')
    keys = ('TotalDPS', 'CombinedDPS', 'Life ', 'EnergyShield', 'TotalEHP', 'Armour', 'Evasion', 'Spirit', 'Resist',
            'MaximumHitTaken', 'ManaPerSecondCost', 'ManaLeechRate', 'ManaRegenRecovery', 'MH.CritChance', 'Speed ')
    print('\n'.join(l for l in rr.splitlines() if l.startswith(keys) or l.startswith('[group 1]') or l.startswith('[group 2]') or l.startswith('[group 3]')))
