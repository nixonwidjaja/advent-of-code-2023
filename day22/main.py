from collections import defaultdict, deque


def solve(bricks):
    bricks.sort(key=lambda b: b[0][2])
    support = defaultdict(set)
    graph = {}
    for i, ((x1, y1, z1), (x2, y2, z2)) in enumerate(bricks):
        z = 0
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                below = graph.get((x, y), None)
                if below is not None:
                    z = max(z, below[1])
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                below = graph.get((x, y), None)
                if below is not None and below[1] == z:
                    support[i].add(below[0])
                graph[(x, y)] = (i, z2 - z1 + z + 1)
    unsafe = set()
    for s in support.values():
        if len(s) == 1:
            unsafe = unsafe.union(s)
    print(len(bricks) - len(unsafe))
    g = defaultdict(list)
    indeg = defaultdict(int)
    for a, dests in support.items():
        for b in dests:
            g[b].append(a)
        indeg[a] += len(dests)

    def bfs(now, graph, indeg):
        q = deque([now])
        count = 0
        while q:
            now = q.popleft()
            count += 1
            for nx in graph[now]:
                indeg[nx] -= 1
                if indeg[nx] == 0:
                    q.append(nx)
        return count - 1

    ans = 0
    for n in unsafe:
        ans += bfs(n, g, indeg.copy())
    print(ans)


def main():
    with open("input", "r") as f:
        bricks = []
        for l in f.readlines():
            l = l.strip()
            if l:
                start, end = l.split("~")
                start = tuple(int(c) for c in start.split(","))
                end = tuple(int(c) for c in end.split(","))
                bricks.append((start, end))
        solve(bricks)


main()
