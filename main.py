#!/usr/bin/env python3
"""Shortest Path Blitz entry.

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out. A case: N M Q, then M directed edges u v w
(non-negative integer weights), then Q queries s t. Each answer is the
exact minimum total weight from s to t, or -1 when unreachable.

Method: queries are grouped by source; one Dijkstra run per distinct
source, stopping as soon as all of that source's targets are settled.
"""
import os
import heapq


def main() -> None:
    in_dir = "/input"
    out_dir = "/output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    if not data:
        return

    pos = 0
    n = data[pos]
    m = data[pos + 1]
    q = data[pos + 2]
    pos += 3

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = data[pos]
        v = data[pos + 1]
        w = data[pos + 2]
        pos += 3
        adj[u].append((v, w))

    by_source = {}
    for idx in range(q):
        s = data[pos]
        t = data[pos + 1]
        pos += 2
        if s in by_source:
            by_source[s].append((t, idx))
        else:
            by_source[s] = [(t, idx)]

    ans = [-1] * q
    INF = float("inf")
    push = heapq.heappush
    pop = heapq.heappop

    for s, targets in by_source.items():
        if s < 0 or s >= n:
            continue
        want = {}
        for t, idx in targets:
            if t in want:
                want[t].append(idx)
            else:
                want[t] = [idx]
        remaining = len(want)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            idxs = want.get(u)
            if idxs is not None:
                for idx in idxs:
                    ans[idx] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "w") as fh:
        fh.write("\n".join(map(str, ans)))
        if q:
            fh.write("\n")


if __name__ == "__main__":
    main()
