"""Minimum spanning tree total weight, or -1 when disconnected.

Reads the single graph file in /input and writes the answer to the
matching file in /output.  Kruskal's algorithm, with the bulk work
pushed into C loops:

- Parsing is list(map(int, data.split())): tokenising and exact
  integer conversion both run in C, at any weight below 2**62.
- Each edge is packed into one integer, (w << 32) + (u << 16) + v.
  Vertices number at most 50,000, so u and v each fit their 16-bit
  field and sorting the packed list orders edges by weight, then u,
  then v.  A list of plain ints sorts measurably faster than a list
  of (w, u, v) tuples, and the sweep unpacks with shifts and masks.
- The sweep is one Python loop with inline path-halving union-find
  (union by rank, ranks in a bytearray), skipping loops, and it stops
  as soon as the tree has n - 1 edges instead of scanning the heavier
  tail.  The total is an exact Python integer, so answers past 2**63
  print in full.
"""

import os


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()

    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        # Too few edges to connect n vertices, loops or not.
        answer = -1
    else:
        it = iter(nums)
        next(it)
        next(it)  # skip the n, m header; the rest is u, v, w triples
        edges = [(w << 32) + (u << 16) + v for u, v, w in zip(it, it, it)]
        del nums, data
        edges.sort()

        parent = list(range(n))
        rank = bytearray(n)
        need = n - 1
        taken = 0
        total = 0

        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            if u == v:
                continue  # a loop never joins two components
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += e >> 32
            taken += 1
            if taken == need:
                break

        answer = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    solve()
