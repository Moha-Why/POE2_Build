"""Guide build plus an ordinary Emerald in the jewel socket the tree already passes through (node 32763)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_final as bf, build_prismatic as bp

JEWEL = """Rarity: RARE
Prism Shard
Emerald
Implicits: 0
12% increased Damage with Spears
11% increased Elemental Damage
11% increased Critical Hit Chance for Attacks
3% increased Attack Speed
"""

def items():
    return bf.items() + [('Jewel@32763', JEWEL)]

NOTES = bf.NOTES + '''
VARIANT: guide build + one ordinary Emerald in jewel socket 32763 (already on the tree path, it was left empty in the first version).
Worth about +7% (2.68M -> 2.88M Lightning Spear), mana still sustains (212.5/s cost vs 216/s recovery).
'''

if __name__ == '__main__':
    out = os.path.join(bp.SCR, 'builds', 'with_jewel.xml')
    t, spec, v, r, ni, nd = bf.solve_attrs(out, itemfn=items, notes=NOTES, title='Prismatic Doryani Ritualist - with jewel')
    print('tree points', len(t) - 1, '->', out)
    print('\n'.join(l for l in r.splitlines() if l.startswith(('TotalDPS', 'Life ', 'TotalEHP', 'ManaPerSecondCost', 'ManaLeechRate'))))
