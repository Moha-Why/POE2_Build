import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import build_final as bf
SAFE_AMULET = """Rarity: RARE
Gale Talisman
Gold Amulet
Implicits: 1
12% increased Rarity of Items found
+140 to maximum Life
8% increased maximum Life
+45% to Fire Resistance
+42% to Cold Resistance
36% increased Critical Hit Chance
"""
def sc(name, cfg_upd, itemkw=None, n_int=13, n_dex=19):
    cfg=dict(bf.CONFIG); cfg.update(cfg_upd)
    out=bf.SCR+f'/builds/sc_{name}.xml'
    bf.make(out, config=cfg, n_int=n_int, n_dex=n_dex, itemfn=(lambda: bf.items(**itemkw)) if itemkw else None)
    r=bf.run(out,'0','groups') if hasattr(bf,'run') else None
    import build_prismatic as bp
    r=bp.run(out,'0','groups')
    vals={}
    for l in r.splitlines():
        p=l.split()
        if len(p)==2:
            try: vals[p[0]]=float(p[1])
            except: pass
    groups=[l for l in r.splitlines() if l.startswith('[group')]
    print(f"== {name}: LS {vals.get('TotalDPS',0)/1e6:.2f}M  life {vals.get('Life')} EHP {vals.get('TotalEHP')} fire {vals.get('FireResist')} cold {vals.get('ColdResist')} light {vals.get('LightningResist')} mana/s cost {vals.get('ManaPerSecondCost')} leech {vals.get('ManaLeechRate')} regen {vals.get('ManaRegenRecovery')}")
    for g in groups[1:3]:
        print('   ', g[:120])
sc('boss_full', {})
sc('boss_conservative', {'configResonanceCount':150,'risingTempestFire':False,'conditionEnemyChilled':False,'conditionChilledEnemyRecently':False,'conditionEnemyIgnited':False,'conditionIgnitedEnemyRecently':False,'conditionUsingFlask':False})
sc('map_pack', {'enemyIsBoss':'None','configResonanceCount':150,'risingTempestFire':False})
sc('boss_full_safeamulet', {}, itemkw=dict(amulet=SAFE_AMULET))
sc('boss_full_no_sacredflame_view', {'conditionEnemyInPresence':False})
