"""Greedy add/swap optimiser for passive notables, evaluated with PoB's misc calculator."""
import sys, os, subprocess, json, collections
sys.path.insert(0, os.path.dirname(__file__))
from treelib import *
import build_prismatic as bp
MAKE = None

from paths import WORK, TOOLS, POB_SRC, LUAJIT, LUA_CPATH
SCR = WORK
LUA = LUAJIT

def evaluate(xml, jobs):
    jf = SCR + '/builds/_jobs.txt'
    with open(jf, 'w') as f:
        for label, add, rem in jobs:
            f.write(f"{label}|{','.join(map(str, add))}|{','.join(map(str, rem))}\n")
    cmd = (f'cd {POB_SRC} && LUA_CPATH="{LUA_CPATH}" POB_WORK="{WORK}" timeout 3000 '
           f'{LUA} {TOOLS}/evalsets.lua {xml} {jf}')
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    res = {}
    for line in r.stdout.splitlines():
        if line.startswith('RES|'):
            p = line.split('|')
            res[p[1]] = dict(dps=float(p[2]), full=float(p[3]), life=float(p[4]), ehp=float(p[5]), crit=float(p[6]), speed=float(p[7]))
        elif line.startswith('ERR|'):
            print(line[:300])
    if 'BASE' not in res:
        print(r.stdout[-2000:], r.stderr[-2000:])
    return res

def path_to(tree, target):
    dist, prev = bfs(tree)
    if target not in dist:
        return None
    p = []
    u = target
    while u not in tree:
        p.append(u); u = prev[u]
    return p

def removal_set(tree, notable, start, keep):
    t2 = set(tree); t2.discard(notable)
    t2 = prune(t2, start, keep - {notable})
    # nodes no longer connected to start are dropped too
    d, _ = bfs({start})
    conn = {start}
    dq = collections.deque([start])
    while dq:
        u = dq.popleft()
        for w in ADJ[u]:
            if w in t2 and w not in conn:
                conn.add(w); dq.append(w)
    return set(tree) - conn

def score(r, base, w_ehp):
    return (r['dps'] / base['dps']) * ((r['ehp'] / base['ehp']) ** w_ehp)

def tree_of(targets):
    return prune(steiner(bp.START, targets), bp.START, set(targets))

def optimise(targets, candidates, locked, budget, xml, w_ehp=0.4, iters=12, make_kwargs=None):
    make_kwargs = make_kwargs or {}
    targets = list(targets)
    for it in range(iters):
        res_make = (MAKE or bp.make)(xml, targets=targets, **make_kwargs)
        tree = res_make[0]
        used = len(tree) - 1
        jobs = []
        adds = {}
        for c in candidates:
            if c in tree: continue
            t2 = tree_of(targets + [c])
            p = sorted(t2 - tree)
            rm = sorted(tree - t2)
            cost = len(t2) - len(tree)
            if cost <= 0 and not p: continue
            adds[c] = (p, max(cost, 1))
            jobs.append((f'add{c}', p, rm))
        rems = {}
        for n in targets:
            if n in locked: continue
            t2 = tree_of([x for x in targets if x != n])
            rs = tree - t2
            if not rs: continue
            rems[n] = rs
            jobs.append((f'rem{n}', sorted(t2 - tree), sorted(rs)))
        res = evaluate(xml, jobs)
        base = res['BASE']
        print(f"iter {it}: used {used}/{budget} DPS {base['dps']:.0f} life {base['life']:.0f} ehp {base['ehp']:.0f} crit {base['crit']:.1f}")
        gains = []
        for c, (p, cost) in adds.items():
            r = res.get(f'add{c}')
            if not r: continue
            g = (score(r, base, w_ehp) - 1) / cost
            gains.append((g, c, cost))
        losses = []
        for n, rs in rems.items():
            r = res.get(f'rem{n}')
            if not r: continue
            l = (1 - score(r, base, w_ehp)) / max(1, len(rs))
            losses.append((l, n, len(rs)))
        gains.sort(reverse=True); losses.sort()
        print('  best adds :', [(round(g*100, 2), N[c]['name'], k) for g, c, k in gains[:6]])
        print('  worst kept:', [(round(l*100, 2), N[n]['name'], k) for l, n, k in losses[:6]])
        spare = budget - used
        changed = False
        if spare < 0:
            l, n, kr = losses[0]
            targets.remove(n)
            print(f'  OVER BUDGET: drop {N[n]["name"]} ({l*100:.2f}%/pt, {kr} pts)')
            continue
        for g, c, k in gains:
            if g <= 0: break
            if k <= spare:
                targets.append(c); changed = True
                print(f'  ADD {N[c]["name"]} (+{k} pts, {g*100:.2f}%/pt)')
                break
            # try swap with worst
            for l, n, kr in losses:
                if l < g * 0.85 and kr + spare >= k:
                    targets.remove(n); targets.append(c); changed = True
                    print(f'  SWAP out {N[n]["name"]} ({l*100:.2f}%/pt, {kr} pts) for {N[c]["name"]} ({g*100:.2f}%/pt, {k} pts)')
                    break
            if changed: break
        if not changed:
            print('  no improving move; done')
            break
    res_make = (MAKE or bp.make)(xml, targets=targets, **make_kwargs)
    return targets, res_make[0]
