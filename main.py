import os
from operator import itemgetter

def main():
    in_name = os.listdir("/input")[0]
    with open("/input/" + in_name, "rb") as f:
        data = f.read()
    # One C-level pass turns the whole file into ints; zip over the same
    # iterator yields (u, v, w) triples without any per-edge Python loop.
    # Sorting by weight only (itemgetter key) keeps equal-weight comparisons
    # to a single int compare instead of full tuple compares.
    it = iter(map(int, data.split()))
    n = next(it)
    next(it)  # m
    if n == 1:
        total = 0
    else:
        edges = list(zip(it, it, it))
        edges.sort(key=itemgetter(2))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
            if u == v:
                continue  # loop: never in a tree
            # iterative find with path halving, inlined (no per-edge call)
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break  # tree complete; remaining edges cannot improve it
        if taken != need:
            total = -1
    os.makedirs("/output", exist_ok=True)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    with open("/output/" + out_name, "wb") as f:
        f.write(str(total).encode())
        f.write(b"\n")

main()
