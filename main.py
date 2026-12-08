"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads a batch of cases from /input/<id>.in and writes one answer per case
to /output/<id>.out.  Standard input is closed and standard output is not
read, so everything goes through those files.

Per case the cheapest exact method is picked from four bounds the task
guarantees: every item fits, a DP over capacities, a DP over values, or
meet-in-the-middle.  A Pareto-frontier DP is kept as a safety net for any
case that meets none of the four (it never should).
"""

import os
from bisect import bisect_right

_INF = 1 << 62


def _cap_dp(items, cap):
    """Max value with total weight <= cap; cost ~ n * cap cells."""
    dp = [0] * (cap + 1)
    for w, v in items:
        dp[w:] = [x if (x := b + v) > a else a for a, b in zip(dp[w:], dp)]
    return dp[cap]


def _val_dp(items, total_value, cap):
    """Max value whose cheapest weight fits in cap; cost ~ n * total_value."""
    dp = [_INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [x if (x := b + w) < a else a for a, b in zip(dp[v:], dp)]
    for j in range(total_value, -1, -1):
        if dp[j] <= cap:
            return j
    return 0


def _subsets(items, cap):
    """All (weight, value) subset sums of items, dropping any over cap."""
    pairs = [(0, 0)]
    for w, v in items:
        pairs += [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
    return pairs


def _prune(pairs):
    """Keep only non-dominated pairs, sorted by increasing weight."""
    pairs.sort()
    out = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            out.append((w, v))
    return out


def _mitm(items, cap):
    """Meet in the middle; cost ~ 2 ** (n / 2)."""
    half = len(items) // 2
    left = _prune(_subsets(items[:half], cap))
    right = _prune(_subsets(items[half:], cap))
    rweights = [p[0] for p in right]
    rvalues = [p[1] for p in right]
    best = 0
    for w, v in left:
        i = bisect_right(rweights, cap - w) - 1
        if i >= 0 and v + rvalues[i] > best:
            best = v + rvalues[i]
    return best


def _frontier(items, cap):
    """Pareto-frontier DP; exact fallback when no bound applies."""
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(fw + w, fv + v) for fw, fv in frontier if fw + w <= cap]
        if not cand:
            continue
        merged = sorted(frontier + cand)
        out = []
        best = -1
        for fw, fv in merged:
            if fv > best:
                best = fv
                out.append((fw, fv))
        frontier = out
    return frontier[-1][1] if frontier else 0


def solve_case(raw_items, cap):
    """Exact max value for one case; raw_items are (weight, value) pairs."""
    items = []
    total_weight = 0
    total_value = 0
    for w, v in raw_items:
        if w <= cap and v > 0:
            items.append((w, v))
            total_weight += w
            total_value += v
    if not items or cap == 0:
        return 0
    if total_weight <= cap:
        return total_value

    n = len(items)
    cap_cost = n * (cap + 1)
    val_cost = n * (total_value + 1)
    if n <= 30:
        mitm_cost = 1 << (n // 2 + 2)
        if mitm_cost < cap_cost and mitm_cost < val_cost:
            return _mitm(items, cap)
    if cap_cost <= val_cost:
        if cap_cost <= 8000000:
            return _cap_dp(items, cap)
    elif val_cost <= 8000000:
        return _val_dp(items, total_value, cap)
    if n <= 30:
        return _mitm(items, cap)
    return _frontier(items, cap)


def main():
    names = sorted(os.listdir("/input"))
    name = names[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    t = nums[0]
    idx = 1
    answers = []
    for _ in range(t):
        n = nums[idx]
        cap = nums[idx + 1]
        idx += 2
        raw = []
        for _ in range(n):
            raw.append((nums[idx], nums[idx + 1]))
            idx += 2
        answers.append(str(solve_case(raw, cap)))
    os.makedirs("/output", exist_ok=True)
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
