import sys
from heapq import heappop, heappush

INF = 1 << 62
MASK = 8191  # node ids are < 5000, so 13 bits hold a node id


def solve_ints(it):
    """it: list of ints, first is T. Returns list of output lines."""
    if not it:
        return []
    t = it[0]
    p = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(t):
        if p + 2 >= len(it):
            break
        n = it[p]
        m = it[p + 1]
        s = it[p + 2]
        p += 3
        hubs = it[p:p + s]
        p += s
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        # Pack each road as one int: weight in the high bits, target low.
        for i in range(p, end, 3):
            adj[it[i]].append((it[i + 2] << 13) | it[i + 1])
        p = end

        dist = [INF] * n
        heap = []
        for h in hubs:
            if 0 <= h < n and dist[h]:
                dist[h] = 0
                push(heap, h)  # packed key: (0 << 13) | h
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & MASK
            if d != dist[u]:
                continue
            for e in adj[u]:
                v = e & MASK
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        reachable = 0
        total = 0
        for d in dist:
            if d != INF:
                reachable += 1
                total += d
        out.append(f"{reachable} {total}")
    return out


def main():
    # Graded runs: the only file in /input is <id>.in and the answer goes
    # to /output/<id>.out; stdin is empty and stdout is not read.
    try:
        import os

        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        for name in names:
            with open("/input/" + name, "rb") as fh:
                raw = fh.read()
            lines = solve_ints(list(map(int, raw.split()))) if raw.strip() else []
            with open("/output/" + name[:-3] + ".out", "w") as fh:
                if lines:
                    fh.write("\n".join(lines) + "\n")
        return
    # Local sample check: read stdin, print the lines.
    data = sys.stdin.buffer.read()
    if data.strip():
        lines = solve_ints(list(map(int, data.split())))
        if lines:
            sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
