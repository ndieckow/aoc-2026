data = open("04.in").read().splitlines()

def compare(a, b):
    # Return True iff the a matches b (respecting wildcards)
    # Also returns a modified version of b with wildcards replaced by values
    new_b = list(b)
    for i,(x,y) in enumerate(zip(a, b)):
        if x != '?' and y != '?' and x != y:
            return False, None
        if x != '?' and y == '?':
            new_b[i] = x
    return True, ''.join(new_b)

def solve(s):
    n = len(s)
    for l in range(1, n+1):
        hyp = s[:l]
        fail = False
        for i in range(1, n//l+1):  # +1 takes care of the remainder thanks to Python's indexing
            matches, hyp = compare(s[i*l : (i+1)*l], hyp)
            if not matches:
                fail = True
                break
        
        if not fail:
            return l
    print(s)

print("Part 1:", sum(solve(s) for s in data))
print("Part 2:", solve("".join(data)))