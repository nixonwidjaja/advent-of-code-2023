from collections import defaultdict


def solve(graph, start, end):
    n, m = len(graph), len(graph[0])
    chx = (0, 0, 1, -1)
    chy = (1, -1, 0, 0)
    junctions = set([start, end])
    for x in range(n):
        for y in range(m):
            count = 0
            for i in range(4):
                newx, newy = x + chx[i], y + chy[i]
                if 0 <= newx < n and 0 <= newy < m and graph[newx][newy] != "#":
                    count += 1
            if count >= 3 and graph[x][y] != "#":
                junctions.add((x, y))
    edges = defaultdict(list)
    q = [(x, y, 0, (x, y), False) for x, y in junctions]
    visited = set()
    while q:
        x, y, step, src, leaving = q.pop()
        if leaving:
            visited.remove((x, y))
            continue
        if (x, y) in junctions and step > 0:
            edges[src].append((x, y, step))
            continue
        visited.add((x, y))
        q.append((x, y, step, src, True))
        for i in range(4):
            newx, newy = x + chx[i], y + chy[i]
            if (
                0 <= newx < n
                and 0 <= newy < m
                and (newx, newy) not in visited
                and graph[newx][newy] != "#"
            ):
                q.append((newx, newy, step + 1, src, False))
    q = [(start[0], start[1], 0, False)]
    visited = set()
    best = 0
    while q:
        x, y, step, leaving = q.pop()
        if leaving:
            visited.remove((x, y))
            continue
        if (x, y) == end:
            best = max(best, step)
            continue
        visited.add((x, y))
        q.append((x, y, step, True))
        for nx, ny, s in edges[(x, y)]:
            if (nx, ny) not in visited:
                q.append((nx, ny, step + s, False))
    print(best)


def main():
    with open("input", "r") as f:
        graph = []
        for l in f.readlines():
            l = l.strip()
            if l:
                graph.append(l)
        start = (0, graph[0].index("."))
        end = (len(graph) - 1, graph[-1].index("."))
        solve(graph, start, end)


main()
