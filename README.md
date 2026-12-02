# Advent of Code 2026
This repository contains my solutions for Advent of Code 2026. I'll also occasionally comment on each problem, such as the complexity of my solution.

The complexity estimates are usually stated in terms of input length or size, although that's not always so clean. If a problem statement fixes the size of something (like the number of colors in day 2), I'll consider it a constant. But if a problem considers, let's say, a grid of a fixed size, I might still state the complexity in terms of the grid size, because it just makes sense.

## Day 01
Python's `Counter` has `most_common` to get the $n$ most common values, which works for part 1, but unfortunately no `least_common`. But under the hood, it just uses `heapq`'s `nlargest`, which also has the counterpart, `nsmallest`. So, in my solution, I just wrote a custom function that takes advantage of this. In hindsight, I could have just used `sorted` with `reverse=True` for part 2 to save an import. But the complexity is unaffected: $\mathcal O(n \log n)$ for both parts.

## Day 02
Assuming the number of colors to be constant, my part 1 solution has $\mathcal O(n)$ complexity, while part 2 has $\mathcal O(n \log n)$ complexity due to the sort. This was a nice problem where a greedy approach works. For part 2, I ended up not following the elves' trick to a tee, observing that we can just sort the elements by "rvbgyo" to obtain maximal distances. But I'm certain that the optimal color sequence is unique.