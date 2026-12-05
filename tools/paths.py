"""Shared locations for the headless Path of Building tooling.

POB_WORK points at the working directory created by setup_pob_headless.sh
(it holds ext/pob2, ext/luajit-src, luarocks_tree and the generated builds/).
"""
import os

WORK = os.environ.get('POB_WORK', os.path.expanduser('~/.pobwork'))
TOOLS = os.path.dirname(os.path.abspath(__file__))
POB_SRC = os.path.join(WORK, 'ext', 'pob2', 'src')
LUAJIT = os.path.join(WORK, 'ext', 'luajit-src', 'src', 'luajit')
LUA_CPATH = os.path.join(WORK, 'luarocks_tree', 'lib', 'lua', '5.1', '?.so') + ';;'
OUT = os.path.join(WORK, 'builds')
os.makedirs(OUT, exist_ok=True)
