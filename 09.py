grid = open("09.in").read().splitlines()
R, C = len(grid), len(grid[0])
grid = {(r,c): ch for r,row in enumerate(grid) for c,ch in enumerate(row)}

def print_grid(g):
    print('')
    for r in range(R):
        print(''.join(g[r,c] for c in range(C)))
    print('')

def in_bounds(r, c):
    return 0 <= r < R and 0 <= c < C

UP, RIGHT, DOWN, LEFT = (-1, 0), (0, 1), (1, 0), (0, -1)
opp = lambda x: (-x[0], -x[1])

print_times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}
traces = set(print_times.keys())
conn = {
    frozenset({UP, RIGHT}): 'L',
    frozenset({UP, DOWN}): '|',
    frozenset({UP, LEFT}): 'J',
    frozenset({RIGHT, DOWN}): 'F',
    frozenset({RIGHT, LEFT}): '-',
    frozenset({DOWN, LEFT}): '7',
}
to_dict = {
    UP: {'|', 'J', 'L'},
    RIGHT: {'-', 'F', 'L'},
    DOWN: {'|', 'F', '7'},
    LEFT: {'-', '7', 'J'},
}

def calc_print_time(grid):
    time = 0
    for r in range(R):
        for c in range(C):
            if (ch := grid[r,c]) not in print_times:
                continue
            time += print_times[ch] * (1 + r + c*1000)
    return time

dom = {(r,c) : traces for r in range(R) for c in range(C)}

#print_grid(grid)

changed = True
while changed:
    changed = False
    for r in range(R):
        for c in range(C):
            if grid[r,c] != '.':
                continue

            # potential connectors; either empty neighbors or existing neighbors which point at you
            pot = []
            forced = []
            
            # UP
            for d in [UP, RIGHT, DOWN, LEFT]:
                dr,dc = d
                if not in_bounds(r+dr, c+dc):
                    continue
                x = grid[r+dr, c+dc]
                if x == '.':
                    pot.append(d)
                elif x in to_dict[opp(d)]:
                    pot.append(d)
                    dom[r,c] = dom[r,c] & to_dict[d]


            assert len(dom[r,c]) > 0, f"OH NOO: {(r,c)}"
            if len(dom[r,c]) == 1:
                grid[r,c] = list(dom[r,c])[0]
                changed = True
            elif len(pot) == 2:
                grid[r,c] = conn[frozenset(pot)]
                dom[r,c] = {grid[r,c]}
                changed = True

print_grid(grid)
print("Part 1:", calc_print_time(grid))

# unfilled cells
cells = [(r,c) for r in range(R) for c in range(C) if grid[r,c] == '.']
cells_inv = {x: i for i,x in enumerate(cells)}

MEM = {}
def solve2(assignment: tuple):
    if assignment in MEM:
        return MEM[assignment]

print(sorted([len(d) for d in dom.values() if len(d) > 1]))