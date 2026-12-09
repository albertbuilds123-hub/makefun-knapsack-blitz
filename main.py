#!/usr/bin/env python3
"""0/1 knapsack: exact solver, file I/O (/input/<id>.in -> /output/<id>.out).

Method picked per case from the bounds the case meets: every usable item
fits -> sum; n <= 30 -> meet in the middle; n*W small -> DP over capacities;
n*total-value small -> DP over values; otherwise a Pareto frontier of
non-dominated (weight, value) pairs. Standard library only, no network.
"""
import bisect
import os


def solve_capacity(items, W):
    # Tight textbook loop over capacities; dp[c] is the best value for
    # capacity exactly c. Items of value 0 never improve it, skip them.
    dp = [0] * (W + 1)
    d = dp
    for w, v in items:
        if v == 0:
            continue
        for c in range(W, w - 1, -1):
            nv = d[c - w] + v
            if nv > d[c]:
                d[c] = nv
    return d[W]


def solve_value(items, W):
    total = sum(v for _, v in items)
    INF = W + 1
    dp = [INF] * (total + 1)
    dp[0] = 0
    for w, v in items:
        if v == 0:
            continue
        for s in range(total, v - 1, -1):
            nw = dp[s - v] + w
            if nw < dp[s]:
                dp[s] = nw
    for s in range(total, -1, -1):
        if dp[s] <= W:
            return s
    return 0


def _subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res += [(sw + w, sv + v) for sw, sv in res if sw + w <= W]
    return res


def solve_mitm(items, W):
    half = len(items) // 2
    right = _subsets(items[half:], W)
    right.sort()
    pruned = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            pruned.append((w, v))
    rw = [w for w, _ in pruned]
    ans = 0
    for w, v in _subsets(items[:half], W):
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0 and v + pruned[i][1] > ans:
            ans = v + pruned[i][1]
    return ans


def solve_pareto(items, W):
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(sw + w, sv + v) for sw, sv in frontier if sw + w <= W]
        merged = sorted(frontier + cand)
        new = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                new.append((sw, sv))
        frontier = new
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    usable = [(w, v) for w, v in items if w <= W]
    if not usable or W == 0:
        return 0
    if sum(w for w, _ in usable) <= W:
        return sum(v for _, v in usable)
    n = len(usable)
    total_v = sum(v for _, v in usable)
    if n <= 30:
        return solve_mitm(usable, W)
    cost_c = n * W
    cost_v = n * total_v
    if cost_c <= 2_000_000 and cost_c <= cost_v:
        return solve_capacity(usable, W)
    if cost_v <= 2_000_000:
        return solve_value(usable, W)
    if cost_c <= 2_000_000:
        return solve_capacity(usable, W)
    return solve_pareto(usable, W)


def main():
    in_dir = os.environ.get("KNAPSACK_INPUT_DIR", "/input")
    out_dir = os.environ.get("KNAPSACK_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        raise SystemExit("no .in file in " + in_dir)
    name = names[0]
    case_id = name[:-3]
    with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
        nums = list(map(int, f.read().split()))
    if not nums:
        raise SystemExit("empty input")
    t = nums[0]
    pos = 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        w = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(items, w)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
