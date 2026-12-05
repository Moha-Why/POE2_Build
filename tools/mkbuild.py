"""Generate a Path of Building (PoE2) XML from a compact Python spec."""
import re, json, html, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import POB_SRC

POB = POB_SRC

_gems = None
def gem_db():
    global _gems
    if _gems is None:
        txt = open(POB + '/Data/Gems.lua').read()
        _gems = {}
        for m in re.finditer(r'\["(Metadata/Items/Gems?/[^"]+)"\] = \{(.*?)\n\t\},', txt, re.S):
            body = m.group(2)
            name = re.search(r'\bname = "([^"]+)"', body)
            gid = re.search(r'gameId = "([^"]+)"', body)
            vid = re.search(r'variantId = "([^"]+)"', body)
            eff = re.search(r'grantedEffectId = "([^"]+)"', body)
            if not (name and gid and vid and eff):
                continue
            _gems.setdefault(name.group(1), (gid.group(1), vid.group(1), eff.group(1)))
    return _gems

def gem(name, level=20, quality=20, enabled=True, count=1, statset=None):
    db = gem_db()
    if name not in db:
        raise KeyError('unknown gem: ' + name)
    gid, vid, eff = db[name]
    return dict(name=name, gid=gid, vid=vid, eff=eff, level=level, quality=quality,
                enabled=enabled, count=count, statset=statset)

def skill_xml(group):
    label = html.escape(group.get('label', ''), quote=True)
    en = 'true' if group.get('enabled', True) else 'false'
    full = 'true' if group.get('fulldps', False) else 'false'
    slot = group.get('slot')
    slot_attr = f' slot="{slot}"' if slot else ''
    out = [f'<Skill enabled="{en}" includeInFullDPS="{full}" label="{label}"{slot_attr} set1="true" set2="false" '
           f'mainActiveSkill="{group.get("main", 1)}" mainActiveSkillCalcs="{group.get("main", 1)}">']
    for g in group['gems']:
        ss = ''
        if g.get('statset'):
            ss = f'<StatSetIndex grantedEffect="{g["eff"]}" index="{g["statset"]}"/>'
        out.append(
            f'<Gem nameSpec="{html.escape(g["name"], quote=True)}" skillId="{g["eff"]}" gemId="{g["gid"]}" '
            f'variantId="{g["vid"]}" level="{g["level"]}" quality="{g["quality"]}" '
            f'enabled="{"true" if g["enabled"] else "false"}" enableGlobal1="true" enableGlobal2="false" '
            f'count="{g["count"]}">{ss}</Gem>' if ss else
            f'<Gem nameSpec="{html.escape(g["name"], quote=True)}" skillId="{g["eff"]}" gemId="{g["gid"]}" '
            f'variantId="{g["vid"]}" level="{g["level"]}" quality="{g["quality"]}" '
            f'enabled="{"true" if g["enabled"] else "false"}" enableGlobal1="true" enableGlobal2="false" '
            f'count="{g["count"]}"/>')
    out.append('</Skill>')
    return ''.join(out)

def build_xml(spec):
    s = spec
    nodes = ','.join(str(n) for n in sorted(set(s['nodes'])))
    attr = s.get('attr', {})
    ov = ' '.join(f'{k}Nodes="{",".join(str(n) for n in sorted(attr.get(k, [])))}"' for k in ('str', 'dex', 'int'))
    items_xml = []
    slots_xml = []
    sockets = list(s.get('jewel_sockets', []))
    for i, (slot, text) in enumerate(s['items'], 1):
        items_xml.append(f'<Item id="{i}">{html.escape(text.strip(), quote=False)}</Item>')
        if slot.startswith('Jewel@'):
            sockets.append((int(slot.split('@')[1]), i))
        else:
            slots_xml.append(f'<Slot name="{slot}" itemId="{i}"/>')
    socket_xml = ''.join(f'<Socket nodeId="{nid}" itemId="{iid}"/>' for nid, iid in sockets)
    skills = ''.join(skill_xml(g) for g in s['skills'])
    cfg = []
    for k, v in s.get('config', {}).items():
        if isinstance(v, bool):
            cfg.append(f'<Input name="{k}" boolean="{"true" if v else "false"}"/>')
        elif isinstance(v, (int, float)):
            cfg.append(f'<Input name="{k}" number="{v}"/>')
        else:
            cfg.append(f'<Input name="{k}" string="{html.escape(str(v), quote=True)}"/>')
    notes = html.escape(s.get('notes', ''), quote=False)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<PathOfBuilding2>
<Build level="{s['level']}" targetVersion="0_1" className="{s['className']}" ascendClassName="{s['ascendClassName']}" mainSocketGroup="{s.get('mainSocketGroup', 1)}" characterLevelAutoMode="false" viewMode="TREE"/>
<Tree activeSpec="1">
<Spec title="{html.escape(s['title'], quote=True)}" treeVersion="0_5" classId="{s['classInternalId']}" ascendClassId="{s['ascendClassId']}" classInternalId="{s['classInternalId']}" ascendancyInternalId="{s['ascendancyInternalId']}" secondaryAscendClassId="0" nodes="{nodes}" masteryEffects="">
<Sockets>{socket_xml}</Sockets>
<Overrides><AttributeOverride {ov}/></Overrides>
</Spec>
</Tree>
<Skills activeSkillSet="1" defaultGemLevel="normalMaximum" defaultGemQuality="0" sortGemsByDPS="true" showSupportGemTypes="ALL" sortGemsByDPSField="CombinedDPS" showLegacyGems="false">
<SkillSet id="1" title="{html.escape(s['title'], quote=True)}">
{skills}
</SkillSet>
</Skills>
<Items activeItemSet="1" useSecondWeaponSet="false">
{''.join(items_xml)}
<ItemSet id="1" title="{html.escape(s['title'], quote=True)}" useSecondWeaponSet="false">
{''.join(slots_xml)}
</ItemSet>
</Items>
<Config>
{''.join(cfg)}
</Config>
<Notes>{notes}</Notes>
</PathOfBuilding2>
'''

def write(spec, path):
    open(path, 'w').write(build_xml(spec))
    return path
