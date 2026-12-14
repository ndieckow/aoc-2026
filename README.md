# Advent of Code 2026
This repository contains my solutions for Advent of Code 2026. I'll also occasionally comment on each problem, such as the complexity of my solution. I was travelling from day 7 to day 12, so I unfortunately didn't have as much time to work on the puzzles during that period.

The complexity estimates are usually stated in terms of input length or size, although that's not always so clean. If a problem statement fixes the size of something (like the number of colors in day 2), I'll consider it a constant. But if a problem considers, let's say, a grid of a fixed size, I might still state the complexity in terms of the grid size, because it just makes sense.

## Day 01
Python's `Counter` has `most_common` to get the $n$ most common values, which works for part 1, but unfortunately there's no `least_common`. But under the hood, it just uses `heapq`'s `nlargest`, which also has the counterpart, `nsmallest`. So, in my solution, I just wrote a custom function that takes advantage of this. In hindsight, I could have simply used `sorted` with `reverse=True` for part 2 to save an import. But the complexity is unaffected: $\mathcal O(n \log n)$ for both parts.

## Day 02
Assuming the number of colors to be constant, my part 1 solution has $\mathcal O(n)$ complexity, while part 2 has $\mathcal O(n \log n)$ complexity due to the sort. This was a nice problem where a greedy approach works. For part 2, I ended up not following the elves' trick to a tee, observing that we can just sort the elements by "rvbgyo" to obtain maximal distances. But I'm fairly certain that the optimal color sequence is unique.

## Day 03
Tough problem for part 2! Took me a bit to figure out how the rotated squares were defined, but there is a clear logic behind it. My solution is pretty brute-force, so it's not super efficient. After collecting all tree locations into a set, I loop through all pairs of trees, ensuring that the second tree is to the right and bottom of the first one (same row is okay). For each pair, I compute their row- and column-distance, which allows me to compute the remaining two corners of the square. If they both happen to be trees, I increment the square count.

For the complexity, let $R$ and $C$ denote the grid size, while $t$ is the number of trees. Also denote the average number of trees per row by $\bar t_r$, so that $t = R \bar t_r$. My part 1 solution has complexity $\mathcal O(R (C + \bar t_r^2))$, which is $\mathcal O(RC^2)$ in the worst case. But I suspect that $\bar t_r = \mathcal O(\sqrt C)$ for most inputs, which would make the complexity $\mathcal O(RC)$.
Part 2 is $\mathcal O(t^2)$, which would be $\mathcal O((RC)^2)$ in the worst case and $\mathcal O(R^2 C)$ under the $\sqrt C$-assumption.

## Day 04
I REALLY struggled with this one. In hindsight, it seems fairly easy, but sometimes it just is like that. For part 1, I originally wanted to do implement an algorithm which incrementally builds a solution, a bit like dynamic programming. Except that I couldn't really figure out how to do it exactly. Then, I switched to a brute force with some simple exceptions, which took me ages to debug, although it did eventually give me the answer for part 1 (I decided to keep it in the repo: `04_bad.py`). But I tackled it from the wrong direction: I generated a hypothesis for the entire string and then found the shortest generating prefix.

Luckily for part 2, I stopped being stupid and actually came up with a smart solution. If you instead make a hypothesis on the length of the shortest generating prefix, it is much easier to check whether it works: simply compare its repetition with the real string while filling in the wildcards (`?`) along the way. The last step is crucial and makes the brute force feasible even for the concatenated string.

## Day 05
Just BFS. In general, the complexity is $\mathcal O(V + E)$, but in this case, it actually depends on the answer, not the input size, since $V$ is the number of unique reachable values (at least in part 2).

## Day 06
This was a nice problem. For part 1, you can just choose some coordinates for one of the corners as well as the direction of its two neighbors, and the rest of the coordinates then emerge uniquely.

For part 2, I just brute force all symmetries of the square (see [Dihedral group of order 8](https://en.wikipedia.org/wiki/Dihedral_group_of_order_8)) and use the first one that works (which should also be the only one). After computing the shift, we can extract the 2026 coordinate.

## Day 07
Part 1 is easy, but then part 2 is quite unexpected. This is essentially a CSP, and I think you can perhaps solve it using standard CSP algorithms. But it is also possible to transform everything into a very big linear system and then just solve it, which seems to be the easier approach. Basically, "A is between B and C" translates into $A + B - 2C = 0$ while "A is (x,y) from B" becomes $A = B + (x,y)$ and "A is at (x,y)" is of course $A = (x,y)$ (in all cases, these are actually two equations, one for each coordinate).
However, this system is underdetermined and `np.linalg.lstsq` doesn't yield a good solution. So it's better to frame it as a linear program instead (optimizing for nothing, but satisfying the equality constraints).
If you require that every variable be an integer, you won't find a solution. This threw me off, because I was expecting each point to have integer coordinates, but nothing in the problem statement requires that.

## Day 08
This was a nasty problem. Like yesterday, part 1 was deceptively easy, as you can just simulate the password generation procedure. This approach fails for part 2 because generating the password until for the desired length would take forever. The key observation is that the part we care about is generated in the $n$-th step of the procedure, where $n$ is the smallest integer satisfying $s + \sum_{i=1}^n i \geq \mathrm{start} + 10^{14} + \mathrm{length}$. Because the $n$-th step makes use of `pw[n-1 : 2*n-1]` we have all the information we need once the password has length at least $2n-1$. This turns out to be quite feasible (around 15 seconds on my PC). Finding this $n$ comes down to solving a quadratic equation since $\sum_{i=1}^n = \frac{n^2+n}{2}$, and is fast. The tricky step is actually finding the right starting index within the generated string. For me, this was the main source of frustration but I eventually got it after several conceptual mistakes and off-by-one errors.