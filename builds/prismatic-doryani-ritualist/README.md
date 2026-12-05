# Prismatic Doryani — Lightning Spear Ritualist (PoE2 0.5.5)

*Huntress / Ritualist. Every element hits at −200% enemy resistance. Built and measured in Path of Building (PoE2 fork, Dec 2 2026 data) in a headless runner. Not tested in game.*

> **Update, 5 Dec:** the tree passes through an empty jewel socket (node 32763). One ordinary Emerald (spear damage, elemental damage, attack crit chance, attack speed) takes Lightning Spear from 2.68M to 2.88M, and mana still sustains. Use [`variants/pob-code-with-jewel.txt`](variants/pob-code-with-jewel.txt). The comparisons with the meta Gemling and high-end Lightning Spear builds, the mirror-tier model (5.9M) and the verdict are in [RESULTS.md](RESULTS.md).

## TL;DR

- **Doryani's Prototype** gives enemies in your Presence the same Lightning Resistance as you. You drive yours to the **−200% floor** with three Ventor's Gambles. Doryani's also stops your own lightning resistance from mattering when you take damage, so the −200% never hurts you.
- **Sacred Flame** in the off hand makes enemies in your Presence resist *all* elemental damage at their **lowest** resistance. That turns fire and cold into −200% too.
- **Ritualist's third ring slot and Mystic Attunement** (25% stronger rings and amulet) pay for the −200% *and* overcap your fire and cold resistance from the same three rings.
- **PoB results (pinnacle boss, full rotation):**
  - Lightning Spear: **≈2.7M DPS**
  - Glacial Lance: ≈1.9M
  - Conservative boss setup: ≈1.5M
  - Map packs: ≈1.8M
- **Defences:** ≈2.7k life, ≈5.6k effective HP, 75/75/−200/25 resistances (fire/cold/lightning/chaos). Mana is fully sustained.
- **The engine alone is worth about 9×** against a +50%-resistance boss in PoB: the same character with normal gear does ≈0.3M. Against a 0%-resistance monster it's worth about 3×.

| | Lightning Spear DPS (PoB) |
|---|---|
| Full build, pinnacle boss, full rotation | **2.68M** |
| Pinnacle boss, conservative (Trinity at 150, two elements for Rising Tempest, only Shock assumed) | 1.46M |
| Map pack (non-boss, Trinity at 150) | 1.77M |
| Stage 1: rare sceptre instead of Sacred Flame, Elemental Focus instead of Garukhan's Resolve | 0.64M |
| Safe-amulet variant (rare amulet instead of Rondel of Fragility) | 2.11M, with 3.16k life and 6.4k effective HP |
| Same character, Sacred Flame removed | 1.08M |
| Same character, Doryani's removed | 0.45M |
| Same character, no engine at all (normal body, sceptre and rings) | 0.30M |

## Is it unique?

These pieces have all been used before, but never together:

- **Lightning Spear Amazon** is a popular build (Maxroll, Mobalytics and poe-vault guides).
- **Doryani's Prototype with negative lightning resistance** has been used for Skeletal Storm Mages, a Tactician "Build of the Week", a Nightfall Infernalist and a Gemling spectre build.
- **Garukhan's Resolve** shows up in Primal Strikes setups.

Searches for Doryani's + Sacred Flame, or Doryani's + Ritualist with three Ventor's Gambles, returned nothing. Lightning Spear here is just the delivery skill: the engine works for any elemental hit, which is why the boss rotation also uses Glacial Lance (cold) and Explosive Spear (fire).

## Why it breaks

1. **Resistance override.** Doryani's sets enemy lightning resistance equal to yours, overriding the boss's own value. PoB assumes +50% resistance for pinnacle bosses, so this goes from ×0.5 damage to ×3.0. Exposure, curses and penetration do nothing on top of it.
2. **Every element uses that resistance.** Sacred Flame's aura makes fire and cold damage use the lowest resistance, which is now −200%. Removing Sacred Flame drops Lightning Spear from 2.68M to 1.08M, because the 50% extra fire and the spear's flat fire and cold stop benefiting.
3. **Three rings at 1.25× strength.** Ventor's Gamble rolls −40 to +40 on each resistance. Roll lightning negative and fire/cold positive, and the third ring plus Mystic Attunement turn three medium rolls into −117% lightning and +115% fire/cold.
4. **Garukhan's Resolve with crit sitting under 50%.** Crit chance is capped at 50%, but it is rolled twice. At about 33% raw crit that becomes 56% effective, and double crits double the bonus. It was worth +40% in PoB's support comparison.
5. **Trinity, Rising Tempest and Elemental Conflux.** All three need different elements. Because every element hits equally hard here, the three-skill boss rotation costs no damage.

**Lightning resistance (yours, which enemies copy):**

| Source | Value |
|---|---|
| Endgame penalty | −60 |
| Act 2 quest (Spires of Deshar, automatic) | +10 |
| Ritualist small passive "Reduced Resistances" (required for Unfurled Finger) | −20 |
| Three Ventor's Gamble (−34, −31, −29) × 1.25 | −117.5 |
| Rondel of Fragility (−30 × 1.25) | −37.5 |
| **Total** | **−225, capped at −200** |

You have about 25 points of slack. Ventor's rolls around −25 to −30 lightning are enough, so you don't need perfect rings.

**Traps:**
- **Rakiata's Flow** inverts resistance, so −200% becomes +200% and damage goes *negative* in PoB.
- **Penetration and "ignore resistance" effects** do nothing below 0%. Choir of the Storm's "crits ignore lightning resistance" would even raise the enemy back to 0%.

## Ascendancy (Ritualist, 8 points)

1. **Physical Damage → Corrupted Lifeforce** (15% more damage against enemies with Blood Boils; Blood Boil marks enemies in your Presence). PoB doesn't parse this line, so all numbers here are about 15% low.
2. **Reduced Resistances → Unfurled Finger** (+1 ring slot). The −20% all resistances is the cheapest of the three prerequisite options, and it helps the lightning total.
3. **Attributes → Mystic Attunement** (25% stronger rings and amulet).
4. **Life Recovery Rate → Wildwood Persistence** (recovery scales with missing life). Swap in Intricate Sigils if you want a third charm slot.

## Passive tree — 118 points from the Huntress start (level 95)

Each line gives points added, then the running total. Notables passed on the way are in brackets.

1. Honed Instincts +5 (5)
2. Harness the Elements +8 (13)
3. Imbibed Power +4 (17)
4. Agile Succession +4 (21)
5. Sharp Sight +7 (28)
6. Serrated Edges +2 (30)
7. Near Sighted +4 (34)
8. Heartstopping +6 (40)
9. Struck Through +2 (42)
10. Heartbreaking +2 (44)
11. Coming Calamity +5 (49)
12. Nature's Bite +5 (54)
13. Throatseeker +4 (58)
14. Frazzled +7 (65)
15. Falcon Dive +6 (71)
16. Javelin +4 (75)
17. Roll and Strike +6 (81) [Focused Thrust]
18. Crashing Wave +7 (88)
19. Moment of Truth +3 (91)
20. Mindful Awareness +4 (95) [Flow Like Water]
21. Echoing Frost +6 (101)
22. Echoing Flames +2 (103)
23. Echoing Thunder +1 (104)
24. Mana Cost Efficiency (small passive) +3 (107)
25. Critical Exploit +3 (110)
26. Alternating Current +4 (114)
27. Loose Flesh +4 (118)

**Attribute nodes:** the tree has 34 "+5 to any Attribute" nodes. Set **13 to Int, 19 to Dex and 2 to Str**; the exact split is in the PoB. That meets Str 63, Dex 157 and Int 157 (level 20 Trinity and Conflux need 157 Int) with gear Int from the helmet and boots.

**How the tree was chosen:** a greedy optimizer scored every candidate notable on PoB's own DPS × effective-HP output, per point spent. It swapped out Precise Point, Catalysis, Exploit and the extra-damage notables, and swapped in crit, Shock magnitude and Mindful Awareness.

## Skills

| Skill | Links | Notes |
|---|---|---|
| **Lightning Spear** (main) | Garukhan's Resolve, Elemental Armament II, Rising Tempest, Deliberation, Oisin's Oath | Garukhan's Resolve and Oisin's Oath are lineage supports. Before Garukhan's, use Elemental Focus (stage 1). |
| **Glacial Lance** (cold hit, boss weave) | Elemental Focus, Inexorable Critical I, Close Combat II, Supercritical, Rapid Attacks I | About 1.9M on its own. It provides the cold element for Rising Tempest and Trinity. |
| **Explosive Spear** (fire hit) | Heightened Accuracy I, Pinpoint Critical | Just needs to be used every few seconds. |
| Herald of Thunder, Herald of Ice | — | Clear speed, and Coming Calamity's 40% increased damage. |
| Trinity (100 Spirit) | — | 6% more elemental damage per 30 affinity, so 60% at 300. Affinity builds per element dealt, which is why the boss rotation uses three skills. |
| Elemental Conflux (60 Spirit) | — | 59% more damage for a random element. That's roughly 20% on average here, because all three elements hit equally hard. |
| Purity of Fire (from Sacred Flame) | — | No reservation. |
| Blood Boil (from Ritualist) | — | Needed for Corrupted Lifeforce. PoB shows no Spirit cost; if it has one, drop Herald of Ice. |

Each support is used only once. The PoB uses five supports per skill.

**Spirit:** about 250 (100 base + 100 Sacred Flame + 51 from Ventor's at 1.25×). 220 is reserved, leaving 30 spare.

**Mana:** Lightning Spear costs 76 mana per throw (gem level 23 from the spear, three +20% supports, 8% cost efficiency), about 210/s at 2.76 throws per second.
- **Leech:** Oisin's Oath makes mana leech work off elemental damage instead of physical. With "Leech 8.5% of Physical Attack Damage as Mana" on the gloves, leech hits its cap of 168/s.
- **Regeneration:** 48/s.
- **Net:** about 216/s recovered against 210/s spent, so it's self-sustaining.

## Rotation

- **Mapping:** spam Lightning Spear and stay close. Presence is a 4 m radius, and only enemies inside it get the −200%; anything outside takes about a third of the damage. Alpha's Howl doubles Presence to 8 m (see the variants section).
- **Bosses:** Glacial Lance, then Explosive Spear, then spam Lightning Spear. Re-weave Glacial Lance and Explosive Spear every 3–4 s to keep Rising Tempest at three elements and Trinity affinity high. Stand inside 4 m. Flask up for Imbibed Power.

## Weapon sets

Only weapon set 1 is used: the spear plus Sacred Flame. Weapon-set passive points only give free nodes if you actually play both sets, so this build doesn't use them.

## Gear (PoB values)

| Slot | Item | What matters |
|---|---|---|
| Main hand | Rare **Flying Spear** | Flat fire, cold and lightning (ideally all three), crit chance, attack speed, +level of Projectile Skills. 2× Perfect Storm Rune. |
| Off hand | **Sacred Flame** (Shrine Sceptre) | Required for "lowest resistance" plus 40–60% extra fire. Drops only from **Arbiter of Ash**. Until then, a rare Shrine Sceptre still gives 100 Spirit (stage 1). |
| Body | **Doryani's Prototype** | 2× Perfect Body Rune (+75 life each). |
| Rings ×3 | **Ventor's Gamble** | Lightning about −25 to −40, fire and cold positive, plus life and Spirit. |
| Amulet | **Rondel of Fragility** | 30–50% increased damage, 15–30% skill speed, 20–30% crit chance and −30% all resistances (lightning negative is good here), all ×1.25 from Mystic Attunement. The safe option is a rare amulet with % life. |
| Helmet | Rare (Gladiatorial Helm in PoB) | Life, armour/evasion, accuracy, crit chance, cold res, Int. |
| Gloves | Rare | Life, flat fire and lightning to attacks, attack speed, fire res, **mana leech**. |
| Boots | Rare | 35% movement speed, life, armour/evasion, cold res, Int, Dex. |
| Belt | Rare Plate Belt | Life, fire res, Str, chaos res, regen, charm slots. |
| Charms | **The Black Cat** (Grounding Charm) plus Thawing | The Black Cat makes enemy lightning damage unlucky after you're shocked, which helps the build's one weakness. |
| Flasks | Life and mana | Imbibed Power needs a flask active. |

**Fire and cold:** −60 endgame, −20 Ritualist, +116 / +115 from the three Ventor's, −37.5 Rondel, +81 fire (gloves, belt), +80 cold (helmet, boots). Both cap at 75%, and Purity of Fire adds more fire.

## Defence (PoB)

- **Pool and mitigation:**
  - Life 2.70k; effective HP 5.55k
  - Armour 1.5k, evasion 2.0k (18% evade)
  - Fire/cold max hit ≈9.8k; physical and lightning max hit ≈2.9k
- **Recovery:** Loose Flesh recoups 20% of elemental damage taken as life. Wildwood Persistence helps too. The PoB adds 26 life regen and runs Mindful Awareness.
- **Weak spots:**
  - **Lightning:** your lightning resistance never applies to damage you take. Doryani's armour-to-lightning only helps against small hits. A big lightning slam does full damage to a 2.7k life pool.
  - **Charm:** The Black Cat makes lightning hits unlucky after you're shocked.
  - **Positioning:** you play inside 4 m.
- **Safer swap:** a rare amulet with +140 life and 8% increased life instead of Rondel. That gives 3.16k life and 6.4k effective HP, still at 2.11M DPS, with lightning at −186%.

## Progression

1. **Level** with Lightning Spear (or any spear skill) on a normal Huntress tree. Take Corrupted Lifeforce first.
2. **From level 64:** Doryani's Prototype, three Ventor's Gambles (once Unfurled Finger is taken) and Rondel of Fragility. Lightning Spear now hits at about −200%. Don't wear Doryani's before your lightning resistance is strongly negative: it removes your own lightning resistance from damage you take.
3. **Next:** a rare Shrine Sceptre off-hand for 100 Spirit, then Trinity and Conflux. Get Oisin's Oath and a mana-leech glove suffix for sustain.
4. **Stage 1 PoB** (`pob-code-stage1.txt`) is this state: about 0.64M boss DPS. Only lightning is at −200% here; fire and cold still face normal resistances.
5. **Final upgrades:** Garukhan's Resolve (expensive lineage gem, +40%), then Sacred Flame (Arbiter of Ash), which multiplies everything by about 2.5×.

## Verified vs untested

**Verified in PoB, using the game data shipped with PoB:**
- The resistance math (PoB floors resistance at −200% for monsters too).
- The Doryani's override, and Sacred Flame's lowest-resistance rule applying to fire and cold.
- Every DPS, mana, Spirit and attribute number on this page.
- Support values and costs.
- Rakiata's Flow going negative.

**Untested in game:**
- Whether Sacred Flame's lowest-resistance rule really reads the Doryani's-overridden lightning value. It should, and PoB computes it that way, but nobody seems to have documented it.
- Whether the in-game monster resistance floor is −200%.
- Blood Boil's Spirit cost, and Corrupted Lifeforce's real uptime.
- How easily Trinity reaches 300 affinity in practice, and exactly how Rising Tempest counts "different element" skills.
- **Boss resistances:** PoB assumes +50% for pinnacle bosses. The engine replaces whatever the real value is, so boss DPS is the same either way. What changes is how big the "×9 vs no engine" number is.

## What could go wrong

- **Big lightning hits** (Doryani's downside) and a modest life pool. Play range-aware, use The Black Cat, or take the safe amulet.
- **Leaving 4 m Presence range** turns the engine off for those enemies.
- **Price and availability:** Garukhan's Resolve and Sacred Flame. Stage 1 is still a strong build.
- **Charm or flask uptime:** the PoB assumes a flask is active and the enemy is shocked, chilled and ignited. Lightning Spear shock is 22% on hit and 100% on crit. Ailments from Glacial Lance and Explosive Spear may be lower against bosses than PoB assumes.
- **Patch changes:** 1.0 (Dec 11) reworks the tree, and the Doryani's / Sacred Flame interaction could change.

## Files

- `pob-code.txt` — final build (import in Path of Building PoE2).
- `pob-code-stage1.txt` — before Sacred Flame and Garukhan's Resolve.
- `prismatic-doryani-ritualist.xml`, `stage1-before-sacred-flame.xml` — the same builds as XML.
- `variants/pob-code-with-jewel.txt` — final build plus an Emerald in the empty socket (recommended).
- `variants/pob-code-mirror-tier-model.txt` — perfect-roll, level 100 model. Mana doesn't sustain; see RESULTS.md.
- `RESULTS.md` — all measured numbers, comparisons, verdict and open questions.

## Sources

- [Doryani's Prototype — poe2db](https://poe2db.tw/us/Doryanis_Prototype)
- [Sacred Flame — poe2wiki](https://www.poe2wiki.net/wiki/Sacred_Flame)
- [Open Weakness — poe2wiki](https://poe2wiki.net/wiki/Open_Weakness) (why Amazon's 50% was discounted)
- [Predatory Instinct — poe2db](https://poe2db.tw/us/Predatory_Instinct)
- [Doryani's Tactician Build of the Week](https://www.pathofexile.com/forum/view-thread/3852262)
- [Doryani's Prototype builds on PoB Archives](https://pobarchives.com/builds/9Xmx9Rdj?sort=life&goldenPage=2)
- [Doryani's Skeleton Storm Mage guide (note.com)](https://note.com/kuro_yagi/n/nd61c0edaf504?hl=en)
- [Lightning Spear Amazon — Maxroll](https://maxroll.gg/poe2/build-guides/lightning-spear-amazon)
- [Lightning Spear Amazon — poe-vault](https://www.poe-vault.com/poe2/huntress/amazon/lightning-spear-endgame-build)
- [Garukhan's Resolve in a Primal Strikes build (Mobalytics)](https://mobalytics.gg/poe-2/builds/primal-strikes-melee-huntress-screamheart)
- [Ritualist three-ring builds (Mobalytics)](https://mobalytics.gg/poe-2/ritualist-builds)
- Path of Building PoE2 (game data and calculations), commit 97b8e1d.
