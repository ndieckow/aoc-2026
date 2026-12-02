from collections import Counter
import math
import heapq

data = [int(x) for x in open("01.in").read().splitlines()]

def top3items(c: Counter, least: bool = False):
    f = heapq.nlargest if not least else heapq.nsmallest
    return [x[0] for x in f(3, c.items(), key=lambda x: x[1])]

c = Counter(data)

print("Part 1:", math.prod(top3items(c, False)))
print("Part 2:", math.prod(top3items(c, True)))