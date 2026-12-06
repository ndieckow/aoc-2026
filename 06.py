from collections import defaultdict
from math import sqrt

data = open("06.in").read().splitlines()
adj = defaultdict(list)

for row in data:
    a, b = row.split('-')
    for x in b.split(','):
        adj[int(a)].append(int(x))
        adj[int(x)].append(int(a))

N = int(sqrt(len(adj)))
grid = dict()

for id,nbs in adj.items():
    if len(nbs) == 2:
        grid[0,0] = id
        grid[0,1] = nbs[0]
        grid[1,0] = nbs[1]
        break

for r in range(N):
    for c in range(N):
        if (r,c) in grid:
            continue
        if r == 0:
            prev = grid[r,c-1]
            for nb in adj[prev]:
                if nb != grid[r,c-2] and len(adj[nb]) <= 3:
                    grid[r,c] = nb
                    break
        else:
            prev = grid[r-1,c]
            valid_nbs = [nb for nb in adj[prev] if nb not in grid.values()]
            assert len(valid_nbs) == 1, f"{r,c,valid_nbs}"
            grid[r,c] = valid_nbs[0]

print("Part 1:", grid[N//2,N//2])

coord = {}
for r,c in grid:
    if grid[r,c] in [1,2,3,2026]:
        coord[grid[r,c]] = (r,c)

def check_orientation(coord):
    r1, c1 = coord[1]
    r2, c2 = coord[2]
    r3, c3 = coord[3]
    return r2 - r1 == 29 - 47 and r3 - r2 == 56 - 29 and c2 - c1 == 59 - 30 and c3 - c2 == 35 - 59

def apply(coord, f):
    return {k: f(v) for k,v in coord.items()}

# part 2
found = False
for _ in range(4):
    coord = apply(coord, lambda x: (x[1], -x[0]))  # rotate
    if check_orientation(coord):
        break
    coord = apply(coord, lambda x: (x[1], x[0]))  # flip
    if check_orientation(coord):
        break
    coord = apply(coord, lambda x: (x[1], x[0]))  # flip back

dr, dc = 47 - coord[1][0], 30 - coord[1][1]
for id in coord:
    r, c = coord[id]
    coord[id] = r+dr, c+dc

print("Part 2:", ','.join(str(x) for x in coord[2026]))