import json, collections, heapq, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import POB_SRC
TREE=os.path.join(POB_SRC, 'TreeData', '0_5', 'tree.json')
T=json.load(open(TREE))
N={int(k):v for k,v in T['nodes'].items()}
def is_main(v):
    return not v.get('ascendancyName') and not v.get('isOnlyImage')
ADJ=collections.defaultdict(set)
for k,v in N.items():
    for c in v.get('connections',[]):
        j=c['id']
        if j not in N: continue
        a,b=N[k],N[j]
        if bool(a.get('ascendancyName'))!=bool(b.get('ascendancyName')): continue
        if a.get('ascendancyName') and a.get('ascendancyName')!=b.get('ascendancyName'): continue
        ADJ[k].add(j); ADJ[j].add(k)
def allowed(j, unseen=False):
    v=N[j]
    if not is_main(v): return False
    if 'unlockConstraint' in v and not unseen: return False
    if v.get('classesStart'): return False
    return True
def bfs(src_set, unseen=False, blocked=()):
    dist={s:0 for s in src_set}; prev={}
    dq=collections.deque(src_set)
    while dq:
        u=dq.popleft()
        for w in ADJ[u]:
            if w in dist or w in blocked or not allowed(w,unseen): continue
            dist[w]=dist[u]+1; prev[w]=u; dq.append(w)
    return dist,prev
def steiner(start, targets, unseen=False, order=None):
    tree={start}
    remaining=set(targets)-tree
    while remaining:
        dist,prev=bfs(tree,unseen)
        best=min(remaining,key=lambda x:dist.get(x,10**9))
        if best not in dist: raise Exception(f'unreachable {best} {N[best]["name"]}')
        u=best
        while u not in tree:
            tree.add(u); u=prev[u]
        remaining-=tree
    return tree
def prune(tree,start,targets):
    # remove leaves that aren't targets
    changed=True
    t=set(tree)
    while changed:
        changed=False
        for u in list(t):
            if u==start or u in targets: continue
            if len([w for w in ADJ[u] if w in t])<=1:
                t.remove(u); changed=True
    return t
def desc(j):
    v=N[j]; tag=('K' if v.get('isKeystone') else 'N' if v.get('isNotable') else 'J' if v.get('isJewelSocket') else 'A' if v.get('isAttribute') else 's')+('H' if 'unlockConstraint' in v else '')
    return f"{j:>6} {tag:3} {v.get('name','')[:32]:32} | {' / '.join(v.get('stats',[]))[:170]}"
