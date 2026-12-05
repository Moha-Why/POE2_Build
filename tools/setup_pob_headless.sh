#!/usr/bin/env bash
# Builds the headless Path of Building (PoE2) environment the scripts in this folder use.
#
#   POB_WORK=~/.pobwork bash tools/setup_pob_headless.sh
#
# Everything goes into $POB_WORK (default ~/.pobwork):
#   ext/pob2         PathOfBuilding-PoE2 checkout (game data + calculations)
#   ext/luajit-src   LuaJIT built from the commit PoB's own Dockerfile uses
#                    (Ubuntu's luajit cannot parse PoB's `+=`, `?.`, `continue` and `|x| ->` syntax)
#   luarocks_tree    lua-utf8 and lua-zlib C modules (PoB needs utf8; zlib replaces the GUI's Inflate/Deflate)
#   builds/          XML files written by the build scripts
#
# All numbers in this repo were produced with POB_COMMIT=97b8e1d (PoB PoE2, 2 Dec 2026, game patch 0.5.5).
# For a newer game patch, run with POB_COMMIT=dev (or a newer commit) after PoB has updated its data.
set -euo pipefail

WORK="${POB_WORK:-$HOME/.pobwork}"
POB_COMMIT="${POB_COMMIT:-97b8e1d}"
LUAJIT_COMMIT="2460b3ff93a1c955de3d62cfc825de7d68dc272e"
mkdir -p "$WORK/ext" "$WORK/builds"

if [ "${SKIP_APT:-0}" != "1" ] && command -v apt-get >/dev/null 2>&1; then
  SUDO=""; [ "$(id -u)" != "0" ] && SUDO="sudo"
  $SUDO apt-get update -y
  $SUDO apt-get install -y git build-essential luarocks lua5.1 liblua5.1-0-dev zlib1g-dev
fi

if [ ! -d "$WORK/ext/pob2/.git" ]; then
  git clone https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2 "$WORK/ext/pob2"
fi
git -C "$WORK/ext/pob2" fetch --quiet origin || true
git -C "$WORK/ext/pob2" checkout --quiet "$POB_COMMIT"

if [ ! -d "$WORK/ext/luajit-src/.git" ]; then
  git clone https://github.com/LuaJIT/LuaJIT "$WORK/ext/luajit-src"
fi
git -C "$WORK/ext/luajit-src" checkout --quiet "$LUAJIT_COMMIT"
if [ ! -x "$WORK/ext/luajit-src/src/luajit" ]; then
  make -C "$WORK/ext/luajit-src" -j"$(nproc)"
fi

ROCKS="$WORK/luarocks_tree"
[ -f "$ROCKS/lib/lua/5.1/lua-utf8.so" ] || luarocks --lua-version=5.1 --tree "$ROCKS" install luautf8 0.3.0-1
[ -f "$ROCKS/lib/lua/5.1/zlib.so" ] || luarocks --lua-version=5.1 --tree "$ROCKS" install lua-zlib 1.4-0

echo "Headless PoB ready in $WORK (PoB $(git -C "$WORK/ext/pob2" rev-parse --short HEAD), LuaJIT $(git -C "$WORK/ext/luajit-src" rev-parse --short HEAD))"
echo "Next: export POB_WORK=$WORK && python3 tools/build_final.py"
