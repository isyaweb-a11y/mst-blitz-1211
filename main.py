"""Minimum spanning tree solver (Kruskal + union-find).

Reads the graph from /input/<id>.in and writes the MST total weight
(or -1 when disconnected) to /output/<id>.out.
Standard library only.
"""
import os
import sys


def main():
    # Locate the single input file.
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_dir = "/input"
        out_dir = "/output"
        names = os.listdir(in_dir)
        in_name = None
        for name in names:
            if name.endswith(".in"):
                in_name = name
                break
        if in_name is None:
            in_name = names[0]
        in_path = os.path.join(in_dir, in_name)
        stem = in_name[:-3] if in_name.endswith(".in") else in_name
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Build (weight, u, v) edges; slicing + zip + sort all run in C,
        # so the only Python-level loop is the Kruskal scan itself.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        # Inline find with path halving (no function call per edge):
        # two root searches, then union by size.
        for w, u, v in edges:
            if u == v:
                continue
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(out_path, "wb") as f:
        f.write(("%d\n" % ans).encode())


if __name__ == "__main__":
    main()
