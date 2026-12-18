import numpy as np

data = open("11.in").read().splitlines()

def satisfies_cond(terms, val):
    lg, n = terms[-2], int(terms[-1])
    return (lg == '<' and val < n) or (lg == '>' and val > n)

def sat_gt(val, n):
    return val > n

def sat_lt(val, n):
    return val < n

def run(acc: int, ins_ind: int = 0):
    for ins in data[ins_ind:]:
        terms = ins.split()
        if "if" in terms:
            if not satisfies_cond(terms, acc):
                continue
        if terms[2] == "acc":
            acc += int(terms[4])
        else:
            acc = int(terms[2]) - acc
    return acc

def run_reverse(acc: int):
    accs = np.array([acc], dtype=np.int64)
    for i in range(len(data) - 1, -1, -1):
        print(i, len(accs))
        ins = data[i]
        terms = ins.split()

        cond = None
        if "if" in terms:
            lg, n = terms[-2], int(terms[-1])
            cond_fn = sat_lt if lg == '<' else sat_gt
            cond = lambda val: cond_fn(val, n)

        new_accs = []

        if terms[2] == "acc":
            next_accs = accs - int(terms[4])
        else:
            next_accs = int(terms[2]) - accs

        if cond is None:
            accs = next_accs
        else:
            acc_sat = cond(accs)
            next_acc_sat = cond(next_accs)
            tmp = np.where(acc_sat, np.nan, accs)
            next_accs = np.where(next_acc_sat, next_accs, tmp)
            accs = np.concatenate((next_accs[~np.isnan(next_accs)], accs[~acc_sat & next_acc_sat]))

        """
        for acc in accs:
            # compute potential next value
            if terms[2] == "acc":
                next_acc = acc - int(terms[4])
            else:
                next_acc = int(terms[2]) - acc

            if cond is not None:
                # check next value
                acc_sat = cond(acc)
                next_acc_sat = cond(next_acc)
                if not next_acc_sat:
                    if not acc_sat:
                        new_accs.append(acc)
                    continue
                else:
                    new_accs.append(next_acc)
                    if not acc_sat:
                        new_accs.append(next_acc)
            else:
                new_accs.append(next_acc)
        accs = new_accs
        """

    return set(accs)

print("Part 1:", run(2026))
print(run_reverse(2026))