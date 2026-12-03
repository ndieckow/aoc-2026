data = open("03.in").read().splitlines()

R, C = len(data), len(data[0])

def in_bounds(r, c):
    return 0 <= r < R and 0 <= c < C

ans = 0
for r,row in enumerate(data):
    trees = [c for c,ch in enumerate(row) if ch == '#']
    for i,c in enumerate(trees):
        for nc in trees[i+1:]:
            dist = nc - c
            if r+dist < R and data[r + dist][c] == '#' and data[r + dist][nc] == '#':
                ans += 1
print("Part 1:", ans)

# Part 2
trees = {(r,c) for r in range(R) for c in range(C) if data[r][c] == '#'}
ans2 = 0
for (r1,c1) in trees:
    for (r2,c2) in trees:
        if r1 > r2 or c1 >= c2:
            continue

        dr = r2 - r1
        dc = c2 - c1

        r3 = r2+dc
        c3 = c2-dr

        r4 = r3-dr
        c4 = c3-dc

        if (r3,c3) in trees and (r4,c4) in trees:
            ans2 += 1

print("Part 2:", ans2)