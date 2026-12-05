"""Convert Path of Building codes and XML, fetch codes from pobb.in, and run them headless.

  python3 tools/pob_code.py decode <code-file|code>  > build.xml
  python3 tools/pob_code.py encode build.xml          > code.txt
  python3 tools/pob_code.py fetch  <pobb-id> out.xml   (downloads https://pobb.in/<id>/raw and decodes it)
  python3 tools/pob_code.py run    build.xml [mainSocketGroup]   (prints the headless PoB summary)

Codes use PoB's own format: zlib-deflated XML, URL-safe base64.
"""
import base64, os, subprocess, sys, urllib.request, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import WORK, TOOLS, POB_SRC, LUAJIT, LUA_CPATH


def decode(code):
    code = code.strip()
    return zlib.decompress(base64.urlsafe_b64decode(code + '=' * (-len(code) % 4))).decode('utf-8', 'replace')


def encode(xml_bytes):
    return base64.urlsafe_b64encode(zlib.compress(xml_bytes, 9)).decode()


def run(xml_path, group='0', mode=''):
    cmd = [LUAJIT, os.path.join(TOOLS, 'pob_headless.lua'), os.path.abspath(xml_path), str(group)] + ([mode] if mode else [])
    env = dict(os.environ, LUA_CPATH=LUA_CPATH, POB_WORK=WORK)
    r = subprocess.run(cmd, cwd=POB_SRC, env=env, capture_output=True, text=True, timeout=900)
    return r.stdout + (r.stderr[-2000:] if r.returncode else '')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd == 'decode':
        text = open(arg).read() if os.path.exists(arg) else arg
        sys.stdout.write(decode(text))
    elif cmd == 'encode':
        sys.stdout.write(encode(open(arg, 'rb').read()) + '\n')
    elif cmd == 'fetch':
        req = urllib.request.Request(f'https://pobb.in/{arg}/raw', headers={'User-Agent': 'pob-tools'})
        code = urllib.request.urlopen(req, timeout=30).read().decode()
        open(sys.argv[3], 'w').write(decode(code))
        print('saved', sys.argv[3])
    elif cmd == 'run':
        out = run(arg, sys.argv[3] if len(sys.argv) > 3 else '0', 'groups')
        print('\n'.join(l for l in out.splitlines() if not l.startswith(('Loading', 'Unicode', 'Processing', 'Startup')) and 'issing node' not in l))
    else:
        sys.exit(__doc__)
