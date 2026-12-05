# Headless Path of Building tools

These scripts generate and measure the builds in `builds/` with a headless Path of Building (PoE2), with no GUI. All numbers in this repo come from PoB PoE2 commit `97b8e1d` (2 Dec 2026, game patch 0.5.5).

## Setup (once per machine)

```bash
export POB_WORK=~/.pobwork          # anywhere with ~1 GB free; outputs go to $POB_WORK/builds
bash tools/setup_pob_headless.sh    # apt packages, PoB clone, LuaJIT build, lua-utf8 + lua-zlib
```

- PoB's Lua needs LuaJIT built from commit `2460b3ff` (the one PoB's Dockerfile uses). Distro LuaJIT can't parse PoB's `+=`, `?.`, `continue` and `|x| ->` syntax.
- `pob_headless.lua` swaps PoB's GUI Inflate/Deflate for lua-zlib.
- For a newer game patch, run with `POB_COMMIT=dev` once PoB has updated, then rebuild the trees.

## Scripts

| Script | What it does |
|---|---|
| `build_final.py` | Writes the main Prismatic Doryani Ritualist XML, solves the attribute node split and prints the PoB summary |
| `variant_jewel.py`, `variant_mirror.py`, `make_stage1.py` | Variant builds: jewel-socket fix, mirror-tier model, stage 1 |
| `scenarios.py` | Main build under boss, conservative, mapping and safe-amulet configs |
| `engine_value.py` | DPS with Sacred Flame, Doryani's or both removed |
| `variant_ritualist.py` | Amazon vs Ritualist on the same tree |
| `cmp_sup.py` | Lightning Spear support-gem sweep (one extra support at a time, or one removed) |
| `opt_tree.py` + `run_opt_r.py [iters]` | Greedy notable optimiser scored by PoB's own DPS × effective-HP output per point (`WEHP` env var weights effective HP) |
| `pob_code.py` | Decode or encode PoB codes, fetch from pobb.in, run any XML headless |
| `pob_headless.lua` | Low-level runner: `cd $POB_WORK/ext/pob2/src && LUA_CPATH=... luajit pob_headless.lua build.xml [group] [groups]` |
| `evalsets.lua`, `tab.lua`, `tabskill.lua` | Optimiser worker, plus modifier breakdowns (player-wide, or for the main skill) |
| `treelib.py`, `mkbuild.py`, `build_prismatic.py`, `paths.py` | Passive tree graph and Steiner pathing, spec-to-XML writer, shared items and config, paths |

## Comparing someone else's build

```bash
python3 tools/pob_code.py fetch A5szaDeXYGFN /tmp/gemling.xml
python3 tools/pob_code.py run /tmp/gemling.xml
```

## Notes

- **Enemy model:** configs use PoB's pinnacle boss: +50% elemental resistance, monster level 82, 71,303 ailment threshold.
- **PoB gaps that affect this build:**
  - Corrupted Lifeforce's "15% more vs Blood Boils" is not parsed, so damage is under-counted.
  - "Increased effect of prefixes" on hand-written jewels isn't applied, so jewel values are written in already boosted.
- **Warnings:** "missing node" lines printed on load come from PoB's tree data and can be ignored.
