"""Shortest Path Blitz: fastest exact single-source shortest path solver.

Reads one case from /input/<id>.in (the only file in /input) and writes the
answers to /output/<id>.out. When /input holds no file (local sample checks),
reads stdin and writes stdout instead.

Method (from scratch, stdlib only, deterministic):
- Parse all integers at once with map(int, data.split()).
- Adjacency as a list of lists of (to, weight) tuples: the inner loop walks
  tuples directly, which benchmarks ~40% faster than indexed CSR arrays.
- Group queries by distinct source; within a source, group by target so
  repeated (s, t) pairs are answered once.
- One heapq Dijkstra per distinct source, packed (dist << 15) | node heap
  entries (N <= 25000 < 2**15), exact Python ints (answers can pass 2**53).
- Stamp arrays (seen/dist + a per-source mark) instead of clearing a dist
  list per source -- essential when a case has hundreds of sources.
- Early exit: stop a source's search as soon as every target asked from it
  is settled. s == t answers 0 on the first pop.
"""

import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if len(nums) < 3:
        return []
    n, m, q = nums[0], nums[1], nums[2]

    # ---- adjacency: list of lists of (to, weight) ----
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        adj[nums[idx]].append((nums[idx + 1], nums[idx + 2]))
        idx += 3

    # ---- group queries by source, then by target ----
    ans = [-1] * q
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: i}
        else:
            prev = d.get(t)
            if prev is None:
                d[t] = i
            elif type(prev) is int:
                d[t] = (prev, i)
            else:
                d[t] = prev + (i,)

    # ---- one Dijkstra per distinct source ----
    dist = [0] * n
    seen = [0] * n
    mark = 0
    for s, tmap in by_src.items():
        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [s]  # packed (0 << 15) | s
        remaining = len(tmap)
        while heap:
            key = heappop(heap)
            d = key >> 15
            u = key & 32767
            if seen[u] != mark or dist[u] != d:
                continue
            hit = tmap.get(u)
            if hit is not None:
                if type(hit) is int:
                    ans[hit] = d
                else:
                    for i in hit:
                        ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
                del tmap[u]
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd << 15) | v)

    return ans


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    names = [x for x in names if x.endswith(".in")]
    if names:
        in_path = os.path.join("/input", names[0])
        with open(in_path, "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", names[0][:-3] + ".out")
        out = open(out_path, "wb")
    else:
        data = sys.stdin.buffer.read()
        out = sys.stdout.buffer
    ans = solve(data)
    out.write("\n".join(map(str, ans)).encode())
    if ans:
        out.write(b"\n")
    out.close()


if __name__ == "__main__":
    main()
