import os


def solve_instance(universe_size, subsets):
    full = (1 << universe_size) - 1
    covered_by_all = 0
    for subset in subsets:
        covered_by_all |= subset
    if covered_by_all != full:
        return -1

    # A subset contained in another is never the better choice, and
    # duplicates and empty subsets cannot help a minimum cover.
    subsets = list({subset for subset in subsets if subset})
    subsets.sort(key=int.bit_count, reverse=True)
    kept = []
    for subset in subsets:
        if not any(subset | other == other for other in kept):
            kept.append(subset)
    subsets = kept

    # Renumber elements most-constrained first, so the lowest set bit of
    # an uncovered mask is the branching element and packing bounds walk
    # set bits in that order.
    degree = [0] * universe_size
    for subset in subsets:
        rest = subset
        while rest:
            low = rest & -rest
            degree[low.bit_length() - 1] += 1
            rest ^= low
    order = sorted(range(universe_size), key=lambda e: degree[e])
    renumber = [0] * universe_size
    for new, old in enumerate(order):
        renumber[old] = new
    renumbered = []
    for subset in subsets:
        moved = 0
        rest = subset
        while rest:
            low = rest & -rest
            moved |= 1 << renumber[low.bit_length() - 1]
            rest ^= low
        renumbered.append(moved)
    subsets = renumbered

    covering = [[] for _ in range(universe_size)]
    conflict = [0] * universe_size
    for subset in subsets:
        rest = subset
        while rest:
            low = rest & -rest
            element = low.bit_length() - 1
            covering[element].append(subset)
            conflict[element] |= subset
            rest ^= low
    largest = subsets[0].bit_count()

    def packing_bound(uncovered, cap):
        # Elements no two of which share a subset each need their own.
        bound = 0
        rest = uncovered
        while rest:
            low = rest & -rest
            bound += 1
            if bound > cap:
                return bound
            rest &= ~conflict[low.bit_length() - 1]
        return bound

    # Greedy cover first: branch and bound then only has to beat it.
    uncovered = full
    best = 0
    while uncovered:
        subset = max(subsets, key=lambda s: (s & uncovered).bit_count())
        uncovered &= ~subset
        best += 1
    seen = {}

    def search(uncovered, depth):
        nonlocal best
        if not uncovered:
            if depth < best:
                best = depth
            return
        # Subsets still allowed if this branch is to beat the incumbent.
        remaining = best - depth - 1
        if remaining < 0:
            return
        count = uncovered.bit_count()
        if count > remaining * largest:
            return
        if packing_bound(uncovered, remaining) > remaining:
            return
        if seen.get(uncovered, 999) <= depth:
            return
        seen[uncovered] = depth
        element = (uncovered & -uncovered).bit_length() - 1
        needed = count - (remaining - 1) * largest if remaining else 999
        for subset in covering[element]:
            if (subset & uncovered).bit_count() >= needed:
                search(uncovered & ~subset, depth + 1)

    search(full, 0)
    return best


def solve(data):
    numbers = list(map(int, data.split()))
    if not numbers:
        return b""
    position = 1
    answers = []
    for _ in range(numbers[0]):
        universe_size = numbers[position]
        subset_count = numbers[position + 1]
        position += 2
        subsets = []
        for _ in range(subset_count):
            size = numbers[position]
            position += 1
            subset = 0
            for element in numbers[position:position + size]:
                subset |= 1 << element
            position += size
            subsets.append(subset)
        answers.append(str(solve_instance(universe_size, subsets)))
    return ("\n".join(answers) + "\n").encode()


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as source:
        answer = solve(source.read())
    with open("/output/" + name.replace(".in", ".out"), "wb") as target:
        target.write(answer)


if __name__ == "__main__":
    main()
