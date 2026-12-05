from collections import deque

data = open("05.in").read().split()

def octal(x):
    ans = 0
    fac = 1
    while x > 0:
        div, rem = divmod(x, 8)
        ans += rem * fac
        fac *= 10
        x = div
    return ans

def apply(v, b):
    b = b[1:-1]
    if b[0] == '*':
        w = v * int(b[1])
    elif b[0] == '/':
        w = v // int(b[1])
    elif "->" in b:
        w = int(str(v).replace(b[0], b[-1]))
    elif b == "oct":
        w = octal(v)
    elif b == "bksp":
        w = v // 10
    elif len(b) == 1:
        w = v * 10 + int(b[0])
    return w

def solve(p2 = False):
    nums = set()
    q = deque([0]) if p2 else deque([(0, 0)])
    seen = set()
    while q:
        if p2:
            v = q.pop()
            seen.add(v)
        else:
            v, d = q.pop()
            seen.add((v, d))
            if d == 3:
                nums.add(v)
                continue
        
        for b in data:
            w = apply(v, b)

            if p2:
                if w // (10 ** 4) > 0:
                    continue
                if w not in seen:
                    q.appendleft(w)
            else:
                if (w, d+1) not in seen:
                    q.appendleft((w, d+1))
    
    return sum(seen) if p2 else sum(nums)

print("Part 1:", solve())
print("Part 2:", solve(True))