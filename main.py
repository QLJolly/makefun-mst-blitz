"""Minimum Spanning Tree Blitz solver.

Reads one undirected weighted graph from /input/<id>.in and writes the
exact total weight of its minimum spanning tree (or -1 when the graph is
disconnected) to /output/<id>.out.

Algorithm: Kruskal's algorithm with an iterative union-find
(path halving + union by size), sorting edges by exact integer
weight. The find operation is inlined in the main loop with locals
bound to avoid per-edge function-call overhead. Runs in
O(m log m) time; Python ints keep weights up to 2**62 - 1 and totals
past 2**63 exact.
"""

import os


def main():
    in_path = os.environ.get("MST_INPUT")
    out_path = os.environ.get("MST_OUTPUT")
    if in_path is None:
        name = os.listdir("/input")[0]
        in_path = os.path.join("/input", name)
        out_path = os.path.join("/output", os.path.splitext(name)[0] + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    if n == 1:
        total = 0
    else:
        # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]; build (w, u, v).
        edges = [(nums[i + 2], nums[i], nums[i + 1])
                 for i in range(2, 3 * m + 2, 3)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            # Inline find with path halving for u.
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # Inline find with path halving for v.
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
                    break
        if taken != need:
            total = -1

    with open(out_path, "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
