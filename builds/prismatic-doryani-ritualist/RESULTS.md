# Prismatic Doryani Ritualist — results log (5 Dec 2026)

All numbers: headless PoB PoE2 commit `97b8e1d` (game patch 0.5.5), PoB's pinnacle-boss enemy (+50% elemental resistance) unless stated. They can be reproduced with `tools/` (see `tools/README.md`).

## 1. The build itself

| Scenario | Lightning Spear DPS | Notes |
|---|---|---|
| Guide build, pinnacle boss, full rotation | **2.68M** | Trinity 300 affinity, Rising Tempest with all three elements, enemy shocked/chilled/ignited, flask up. Glacial Lance 1.93M, Explosive Spear 0.56M. |
| Guide build + one Emerald in the empty socket (`variants/with-jewel`) | **2.88M** | Node 32763 sits on the tree path but was left empty. Mana still sustains (212.5/s cost vs 216/s recovery). |
| Boss, conservative | 1.46M | Trinity 150, two elements for Rising Tempest, only Shock, no flask |
| Map pack (non-boss) | 1.77M | Trinity 150, two elements |
| Stage 1 (rare sceptre, Elemental Focus, budget spear) | 0.64M | Before Sacred Flame and Garukhan's Resolve |
| Safe amulet (rare % life amulet instead of Rondel) | 2.11M | 3.16k life, 6.4k effective HP, lightning −186% |
| Same character, no Sacred Flame | 1.08M | |
| Same character, no Doryani's | 0.45M | |
| Same character, no engine at all | 0.30M | Engine worth about 9× against a +50%-resistance boss, about 3× against 0%-resistance map monsters |
| **Mirror-tier model** (`variants/mirror-tier-model`) | **5.87M** (Glacial Lance 4.03M) | See section 2 |

**Defences (guide build):**
- Life 2,702 and effective HP 5,551.
- Armour 1.5k and evasion 2.0k (18% evade).
- Max hit taken: physical and lightning 2.9k, fire and cold 9.8k, chaos 3.6k.
- Resistances 75 / 75 / −200 / 25 (fire/cold/lightning/chaos).

**Mana (guide build):** 76 mana per throw at 2.76 throws/s = 210/s. Recovery: 168/s leech (via Oisin's Oath) + 48/s regen.

## 2. Mirror-tier model

What it changes:
- Perfect rolls on every item.
- Level 100 (123 points).
- Three Emeralds (sockets 32763, 60735, 46882; Agile Succession dropped to fit 122/123 points).
- Level 21 gems.
- Spear: 101–154 fire, 81–123 cold, 12–234 lightning, +5% crit, 28% attack speed, +4 Projectile Skills, plus two Thane Leld's Runes of Spring.

Results:
- **Damage:** Lightning Spear 5.87M, Glacial Lance 4.03M.
- **Defence:** life 2,981, effective HP 6.2k.
- **Mana fails:** about 263/s cost vs 227/s recovery. This needs another fix (Efficiency support, more mana, or a mana flask).

**Not modelled** (real mirror builds use these, so 5.9M is a floor): desecrated and fractured mods, "40–60% increased effect of prefixes" crafted jewels, Voices, amulet anoint, corruptions.

## 3. Versus the meta and high-end builds (same PoB, same pinnacle model)

| Build | Source | Gear | Boss DPS | Life | Effective HP |
|---|---|---|---|---|---|
| Flameblast / Oil Grenade Gemling | [pobb.in/A5szaDeXYGFN](https://pobb.in/A5szaDeXYGFN), level 97 | about 8,132 Divines (author's price notes) | **8.37M** (ignite 8.29M) | 3,505 | 52.5k (armour 40.9k, all four resistances 75 incl. chaos) |
| ″ with the author's PoB-unsupported custom mods (+287% armour from Arctic Armour stages) | same | same | 9.29M | 3,505 | 67.6k |
| "Unkillable Flameblast" Gemling | [pobb.in/slLNuD_mUqsg](https://pobb.in/slLNuD_mUqsg) | ? | 0.10M | 5,604 | 37.7k — looks incomplete (0 Spirit), ignored |
| 0.5 Lightning Spear Deadeye | [pobb.in/cpygShRvRPjb](https://pobb.in/cpygShRvRPjb), level 97 | Headhunter, Kalandra's Touch, fractured/desecrated rares | 2.64M | 1,677 + 1,918 ES | 45.9k (evasion 31k) |
| 0.5 Lightning Spear Infernalist | [pobb.in/PznjURCOycik](https://pobb.in/PznjURCOycik), level 92 | high end | 2.37M | 1,329 + 3,475 ES | 47.4k |
| "10 mirror" tri-stack Lightning Spear Ritualist (0.3 PoB) | [pobb.in/gXCBChWWipF0](https://pobb.in/gXCBChWWipF0), level 100 | 10 mirrors (title claim) | 6.58M | 5,538 | 146k |
| ″ 0.4 update | [pobb.in/1ZNEoE9ylz2x](https://pobb.in/1ZNEoE9ylz2x) | ″ | 2.93M | 5,666 | 143.8k |
| CI Lightning Spear Ritualist (0.4 PoB) | [pobb.in/ZK55tUMeUZ3O](https://pobb.in/ZK55tUMeUZ3O), level 97 | high end | 10.69M | 7,768 ES | 19.2k |
| 0.4 Lightning Spear Deadeye | [pobb.in/ItWvYnrvO6X1](https://pobb.in/ItWvYnrvO6X1), level 99 | high end | 2.34M | 1,604 + 2,371 ES | 50.1k |
| **Prismatic Doryani, guide gear** | this repo | good rares (unpriced) | **2.68M** (2.88M with jewel) | 2,702 | 5.6k |
| **Prismatic Doryani, mirror-tier model** | this repo | perfect rolls | **5.87M** | 2,981 | 6.2k |

**Caveats:**
- Old-patch PoBs (0.2–0.4 trees) reloaded in 0.5 data are approximate. The 6.58M vs 2.93M gap between two versions of the same build shows how much.
- I couldn't find a Twister Gemling PoB: poe.ninja and Mobalytics block automated access. Self-reported Twister numbers range from about 1.6M (mid budget) to 101M (top end, unverified).
- **Ladder context, 0.5.5 softcore:** Gemling holds 33.6% of the ladder (LFCarry). The most-played single build was Flameblast + Oil Grenade Gemling at 16.5% of all characters on day 3, with Twister Gemling at about 12% (AoEAH). LFCarry lists Gemling's main skills as Twister / Spark Cast-on-Crit.

**Takeaways:**
- **Damage on ordinary gear:** with good rares this build matches the boss damage of a Headhunter-level 0.5 Lightning Spear Deadeye.
- **Ceiling:** fully geared it is the strongest current-patch Lightning Spear found. It still trails the 8.4M Gemling and the old-patch 10.7M CI build.
- **Why it's ahead on equal gear:** the high-end Lightning Spears all use Rakiata's Flow, which turns +50% boss resistance into −50% (×3) and does nothing against 0%-resistance monsters. Doryani's + Sacred Flame gives ×6 against bosses and ×3 against everything. If real pinnacle bosses have less resistance than PoB's 50%, those builds lose damage and this one doesn't.
- **Toughness doesn't scale with money:** about 6k effective HP at any budget, against 46–146k for the others. Doryani's leaves lightning hits unmitigated, and the budget goes into damage.

## 4. Verdict (5 Dec 2026)

Worth playing as a unique, high-damage experiment if you accept glass-cannon play. Not the pick for safe or proven farming; that's the Flameblast Gemling.

0.5.5 ends with the 1.0 launch on 11 Dec, and its full passive-tree overhaul. 1.0 patch notes are due 7 Dec.

In-game test plan (cheapest first):
1. Doryani's + 2–3 Ventor's + Rondel on any lightning-skill character: lightning hits on the same monster type should be about 2.5–3× bigger than without Doryani's.
2. Only then Sacred Flame: fire and cold hits (Glacial Lance) should jump about 3×. If they don't, the "prismatic" half doesn't work in game, so stop before buying Garukhan's Resolve.

## 5. Open questions

- **Sacred Flame and Doryani's together:** does "resist based on lowest resistance" read the resistance Doryani's sets? PoB says yes; it's undocumented and untested in game.
- **Resistance floor:** is the in-game monster floor −200%?
- **Blood Boil:** its Spirit cost (PoB shows none), and Corrupted Lifeforce's uptime (PoB doesn't count its 15%).
- **Trinity and Rising Tempest:** can Trinity hold 300 affinity in practice, and how exactly does Rising Tempest count "different element" skills?
- **Mirror-tier mana:** the deficit still needs a fix.
- **Real pinnacle-boss resistances:** PoB assumes +50%.

## Sources

- [LFCarry 0.5.5 builds (ladder shares)](https://lfcarry.com/guides/poe2-builds)
- [AoEAH tier list (day-3 build shares)](https://www.aoeah.com/news/4933--poe-2-10-best-builds-for-league-starter--endgame--poe-2-10-tier-list)
- [poebuilds.cc Gemling builds](https://www.poebuilds.cc/poe2/mercenary/gemling-legionnaire)
- [poebuilds.cc Lightning Spear builds](https://www.poebuilds.cc/poe2?skill=Lightning+Spear)
- [Fubgun Flameblast Oil Grenade guide](https://mobalytics.gg/poe-2/builds/fubgun-flameblast-oil-grenade)
- [Twister Gemling guide](https://mobalytics.gg/poe-2/builds/twister-gemling-legionnaire)
- [1.0 patch notes expected 7 Dec](https://startermeta.com/guides/poe-2-1-0-patch-notes-buffs-nerfs)
- [1.0 release 11 Dec](https://exiledb.com/1-0)
- PoB links in the table above.
