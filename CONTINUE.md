# Where we left off — 5 Dec 2026

Read this first when picking the project back up.

## Goal and ground rules

- Find **OP and unique** Path of Exile 2 builds, not ladder or meta copies. Strange combinations are welcome if they work. Popular pieces are fine if the whole build is unique.
- Be honest about **verified (PoB / game data) vs untested in game**. Ground mechanics in PoB PoE2 data. Check uniqueness with web searches (mobalytics, pobarchives, poebuilds.cc, maxroll).
- **Already done by others, don't re-suggest as new:**
  - Liminal Coil curse stacking
  - Blood Mage Blood Barbs elemental bleed
  - Atziri's Rule mirror loops
  - Bijouborne loops
  - Twister + The Taming
  - Firestorm / Thunderstorm / Icestorm Stormweaver limit stacking
  - Cast-on-Crit Comet Oracle
  - Twister Gemling and Hollow Form Martial Artist (meta)
  - The Deepest Tower (unobtainable)
- **Dropped:** the Double Power / Double Energy ideas (Paladin Invoker, Banner Oracle), which are mana-capped rather than multipliers.

## Current state

- **Main build:** `builds/prismatic-doryani-ritualist/`. Lightning Spear Ritualist where every element hits at −200% enemy resistance:
  - Doryani's Prototype sets enemy lightning resistance equal to yours, and three Ventor's Gambles (×1.25 from Mystic Attunement) plus Rondel of Fragility push yours to −200%.
  - Sacred Flame makes enemies resist every element at their lowest resistance, so fire and cold hit at −200% too.
  - Files: `README.md` (guide), `RESULTS.md` (all numbers and comparisons), PoB codes for the final build and stage 1, and `variants/` (with-jewel, mirror-tier-model).
- **Headline numbers (PoB):**
  - Guide build: 2.68M boss DPS, or 2.88M with an Emerald in the empty socket.
  - Mirror-tier model: 5.87M.
  - Effective HP: about 5.6–6.2k (glass cannon).
  - Reference points: meta Flameblast Gemling 8.37M with 52k effective HP; 0.5 high-end Lightning Spears 2.4–2.6M with 46–47k.
- **Verdict:** fun, unique, high damage per gear. Not the safe or proven farming pick.
- **Pending offers to you:**
  - Patch the jewel into the main build (`variants/with-jewel` already has it).
  - Fix the mirror-tier mana deficit.
  - Make a tankier variant.
  - Add the build to the 0.5.5 "Most Broken Builds" doc.

## Next steps

1. **7 Dec: read the PoE2 1.0 patch notes** for changes to:
   - Items: Doryani's Prototype, Sacred Flame, Ventor's Gamble, Rondel of Fragility.
   - Ritualist nodes: Unfurled Finger, Mystic Attunement, Corrupted Lifeforce.
   - Gems: Garukhan's Resolve, Oisin's Oath, Rising Tempest, Trinity, Elemental Conflux, Elemental Armament II, Deliberation, Lightning Spear, Glacial Lance.
   - Mechanics: monster resistances or the resistance floor, Presence radius.

   If the engine survives, rebuild for 1.0: full tree overhaul. Run `tools/setup_pob_headless.sh` with `POB_COMMIT=dev` once PoB updates, then `opt_tree.py`.
2. **In-game test** (see `RESULTS.md` §4) before buying Garukhan's Resolve or Sacred Flame.
3. **1.0 docs:** re-check the earlier 1.0 theorycraft doc against the real notes.

## Earlier docs (claude.ai artifacts, private)

- "Path of Exile 2 — Most Broken Build Guide": 1.0 theorycraft, slug `3b04375a-a3aa-4544-a9d0-5cc48476da85`.
- "Path of Exile 2 (0.5.5) — Most Broken Builds": https://claude.ai/artifact/Vvp9Q3VU1FGqjxmAswKx9B, slug `ea435b36-0866-4e4c-93f9-5060c9be5f46`.
  - Sections: TL;DR, how the tree was read, brainstorm table, then per build: why it breaks, ascendancy order, tree path, skills, weapon sets, gear, boss rotation, defence, what could go wrong; comparison table; sources.

## Mechanics verified so far (PoB / poe2db data, patch 0.5.5)

- **Resistances:**
  - Penetration can't take resistance below 0%.
  - Rakiata's Flow inverts resistance, so it makes −200% into +200% (damage goes negative in PoB).
  - Doryani's override ignores exposure and curses.
  - Resistance floor is −200% for players and monsters in PoB.
  - Endgame penalty is −60%, and the Act 2 Spires of Deshar quest gives a permanent +10% lightning resistance.
  - PoB's pinnacle boss has +50% elemental resistance; a standard boss has +30%.
- **Presence radius:** 4 m base. Alpha's Howl doubles it.
- **Amazon Open Weakness:** active only while boss life is inside highlighted segments covering 45% of the bar, so 50% more damage and 40% skill speed average about 1.25× over a kill.
- **Crit:**
  - Garukhan's Resolve caps crit chance at 50% but rolls twice, so at the cap it behaves like 100% crit.
  - Inevitable crits (Oracle) re-roll with 70/40/10/0% of the crit bonus.
- **Gem attribute requirement:** `round((5 + (L − 3) × 1.7) × (multi/100)^0.9) + 4`, so a level-20 gem needs 157 and a level-18 gem 137.
- **Support gems:** one copy of each support across all skills (Gemling excepted).
- **Energy (meta skills):**
  - Triggered skills can't generate energy.
  - A triggered skill's cost is its use time, and total use time modifiers count double.
  - Cast on Critical gives 1 energy per monster Power × % of ailment threshold dealt.
- **Monster Power:** normal 1, magic 2, rare 5, unique 20.
- **Trinity:** 6% more elemental damage per 30 affinity (60% at 300). Elemental Conflux: 59% more damage for a random element.
- **Passive points:** 118 at level 95, 123 at level 100. Weapon-set points only help if you use both weapon sets.

## 0.5.5 ladder shares (LFCarry, softcore, 124,113 characters)

| Ascendancy | Share |
|---|---|
| Gemling | 33.6% |
| Martial Artist | 10.4% |
| Disciple of Varashta, Oracle, Spirit Walker | 7.0% each |
| Deadeye | 6.0% |
| Infernalist | 5.3% |
| Stormweaver | 3.0% |
| Witchhunter, Lich | ~1% each |
| Abyssal Lich, Smith of Kitava | 0.9% each |
| Warbringer | 0.7% |
| Amazon | 0.6% |
| Invoker | 0.3% |

## Tooling

`tools/README.md` covers setup and every script. Build files are generated into `$POB_WORK/builds`; copy finished ones into `builds/`.
