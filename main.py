import sys, os
from heapq import heappush, heappop

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    it = iter(nums)
    t = next(it)
    out = []
    INF = 1 << 62
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h] > 0:
                dist[h] = 0
                heappush(heap, (0, h))
        count = 0
        total = 0
        push = heappush; pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"

def main():
    inp = "/input"
    if os.path.isdir(inp):
        files = [f for f in os.listdir(inp) if f.endswith(".in")]
        if files:
            name = files[0]
            with open(os.path.join(inp, name), "rb") as f:
                data = f.read()
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                f.write(solve(data))
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
