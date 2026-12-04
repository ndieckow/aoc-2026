data = open("04.in").read().splitlines()

colors = "roygbv"

ans = 0

for code in data:
    letterset = sorted(set(code) - set("?"))
    if len(letterset) <= 1:
        ans += 1
        continue

    # Trim question marks at start and end
    letters = [(i,x) for i,x in enumerate(code) if x != '?']
    qm = letters[1][0] - letters[0][0] - 1
    if len(letters) == 2 and qm % 2 == 0:
        ans += 2
        continue

    if code[0] == '?':
        hyp = list(colors)
    else:
        hyp = [code[0]]
    
    for x in code[1:]:
        newhyp = []
        if x == '?':
            for h in hyp:
                for y in letterset:
                    newhyp.append(h + y)
        else:
            for h in hyp:
                newhyp.append(h + x)
        hyp = newhyp

    # Each hypothesis is correct;
    # now we want to find the most compressible
    minlen = len(code)+1
    minhyp = None
    for h in hyp:
        for l in range(2, len(h)+1):
            fail = False
            div, rem = divmod(len(h), l)
            strs = ["".join(h[i*l:(i+1)*l]) for i in range(div)]
            for str in strs[1:]:
                if str != strs[0]:
                    fail = True
                    break
            if rem > 0 and not strs[0].startswith("".join(h[-rem:])):
                fail = True
            
            if not fail:
                if l < minlen:
                    minlen = min(l, minlen)
                    minhyp = strs[0]
                break

    ans += minlen
    
print(ans)