# Set Cover Blitz

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/sore-gustian/makefun-set-cover-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/sore-gustian/makefun-set-cover-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Branch and bound from a greedy cover, on 40-bit subset masks. Duplicate,
empty and dominated subsets are dropped first, and elements are
renumbered most-constrained first so the lowest set bit of the uncovered
mask is the branching element: every cover uses one of the subsets
covering it, and an element in a single subset forces that subset.

A greedy cover sets the incumbent, and the depth-first search then only
explores branches that can beat it. Branches are cut when a packing of
elements no two of which share a subset already needs more subsets than
remain, when even the largest subsets cannot cover what is left, when the
next subset covers too few new elements to finish in time, or when the
same uncovered mask was already reached at a shallower depth. When the
search ends, the incumbent is the exact minimum; an element in no subset
answers -1.
