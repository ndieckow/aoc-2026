import math

data = open("08.in").read().splitlines()

seed = data[0].split()[-1]
start, length = [int(x.split()[-1]) for x in data[1:]]

offset = 10**14

# Find the smallest n such that: len(seed) + (1 + 2 + 3 + ... + n) >= start + offset + pwlen
tmp = math.sqrt(1/4 - 2*(len(seed) - start - offset - length))
sol = math.ceil(-1/2 + tmp)

# Half-open range [a,b) of indices which are appended in the `sol`th step
a = len(seed) + sol * (sol - 1) // 2
b = len(seed) + sol * (sol + 1) // 2

pw = seed
n = 0
p1 = True
while len(pw) < 2*sol-1:
    n += 1
    if p1 and len(pw) >= start + length:
        print("Part 1:", pw[start-1 : start+length-1])
        p1 = False
    pw = pw + ''.join(reversed(pw[n-1 : 2*n-1]))
excess = len(pw) - (2*sol-1)
skip = b - (start + offset + length) + 1
print("Part 2:", ''.join(reversed(pw[-excess - sol + skip : -excess - sol + skip + length])))

#skip_back = (start + offset) - a - 1
#print(''.join(reversed(pw[-excess - skip_back - length : -excess - skip_back])))