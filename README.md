# Advent of Code 2026
This repository contains my solutions for Advent of Code 2026. I'll also occasionally comment on each problem, such as the complexity of my solution.

The complexity estimates are usually stated in terms of input length or size, although that's not always so clean. If a problem statement fixes the size of something (like the number of colors in day 2), I'll consider it a constant. But if a problem considers, let's say, a grid of a fixed size, I might still state the complexity in terms of the grid size, because it just makes sense.

## Day 01
Python's `Counter` has `most_common` to get the $n$ most common values, which works for part 1, but unfortunately there's no `least_common`. But under the hood, it just uses `heapq`'s `nlargest`, which also has the counterpart, `nsmallest`. So, in my solution, I just wrote a custom function that takes advantage of this. In hindsight, I could have simply used `sorted` with `reverse=True` for part 2 to save an import. But the complexity is unaffected: $\mathcal O(n \log n)$ for both parts.

## Day 02
Assuming the number of colors to be constant, my part 1 solution has $\mathcal O(n)$ complexity, while part 2 has $\mathcal O(n \log n)$ complexity due to the sort. This was a nice problem where a greedy approach works. For part 2, I ended up not following the elves' trick to a tee, observing that we can just sort the elements by "rvbgyo" to obtain maximal distances. But I'm fairly certain that the optimal color sequence is unique.

## Day 03
Tough problem for part 2! Took me a bit to figure out how the rotated squares were defined, but there is a clear logic behind it. My solution is pretty brute-force, so it's not super efficient. After collecting all tree locations into a set, I loop through all pairs of trees, ensuring that the second tree is to the right and bottom of the first one (same row is okay). For each pair, I compute their row- and column-distance, which allows me to compute the remaining two corners of the square. If they both happen to be trees, I increment the square count.

For the complexity, let $R$ and $C$ denote the grid size, while $t$ is the number of trees. Also denote the average number of trees per row by $\bar t_r$, so that $t = R \bar t_r$. My part 1 solution has complexity $\mathcal O(R (C + \bar t_r^2))$, which is $\mathcal O(RC^2)$ in the worst case. But I suspect that $\bar t_r = \mathcal O(\sqrt C)$ for most inputs, which would make the complexity $\mathcal O(RC)$.
Part 2 is $\mathcal O(t^2)$, which would be $\mathcal O((RC)^2)$ in the worst case and $\mathcal O(R^2 C)$ under the $\sqrt C$-assumption.