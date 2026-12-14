import numpy as np
from scipy.optimize import linprog

data = open("07.in").read().splitlines()

def get_vars(line):
    words = line.split()
    if "between" in words:
        return [words[i] for i in [0,3,5]]
    elif "from" in words:
        return [words[i] for i in [0, -1]]
    else:
        return [words[0]]

vars = set()
for line in data:
    vars |= set(get_vars(line))
vars = sorted(list(vars))
ivars = {v:i for i,v in enumerate(vars)}

n_eq, n_var = 2 * len(data), 2 * len(vars)
A = np.zeros((n_eq, n_var), dtype=np.int64)
b = np.zeros(n_eq, dtype=np.int64)
for i,line in enumerate(data):
    words = line.split()
    if "between" in words:
        ia, ib, ic = [ivars[v] for v in get_vars(line)]
        A[2*i : 2*(i+1), 2*ia : 2*(ia+1)] = -2 * np.eye(2)
        A[2*i : 2*(i+1), 2*ib : 2*(ib+1)] = np.eye(2)
        A[2*i : 2*(i+1), 2*ic : 2*(ic+1)] = np.eye(2)
    elif "from" in words:
        ia, ib = [ivars[v] for v in get_vars(line)]
        A[2*i : 2*(i+1), 2*ia : 2*(ia+1)] = np.eye(2)
        A[2*i : 2*(i+1), 2*ib : 2*(ib+1)] = -np.eye(2)
        b[2*i : 2*(i+1)] = np.array([int(x) for x in words[2].split(',')])
    else:
        ia = ivars[words[0]]
        A[2*i : 2*(i+1), 2*ia : 2*(ia+1)] = np.eye(2)
        b[2*i : 2*(i+1)] = np.array([int(x) for x in words[-1].split(',')])

res = linprog(np.zeros(n_var), A_eq=A, b_eq=b, integrality=np.zeros(n_var))

def extract_loc(x, var):
    i = ivars[var]
    return x[2*i : 2*(i+1)]

print("Part 1:", ','.join(str(int(x)) for x in extract_loc(res.x, "SHOVEL")))
print("Part 2:",','.join(str(int(x)) for x in extract_loc(res.x, "X")))