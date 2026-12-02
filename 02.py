data = open("02.in").read()

colors = "roygbv"
icolors = {v:k for k,v in enumerate(colors)}

def dist(x, y):
    # Ordered distance from x to y
    xi, yi = icolors[x], icolors[y]
    return yi + (yi <= xi) * 6 - xi

def solve(data):
    cur = 'r'
    ans = 0
    for ch in data:
        ans += dist(cur, ch)
        cur = ch
    return ans

# Part 2
corder = {v:k for k,v in enumerate("rvbgyo")}
data2 = sorted(data, key=lambda x: corder[x])

print("Part 1:", solve(data))
print("Part 2:", solve(data2))