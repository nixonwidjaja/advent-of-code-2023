from collections import defaultdict
import heapq


def solve(graph):
    n, m = len(graph), len(graph[0])
    pq = [(0, 0, 0, 0, 0), (0, 0, 0, 2, 0)]
    visited = defaultdict(lambda: 1e9)
    chx = (0, 0, 1, -1)
    chy = (1, -1, 0, 0)
    options = [(0, 2, 3), (1, 2, 3), (0, 1, 2), (0, 1, 3)]
    while pq:
        dist, x, y, dir, step = heapq.heappop(pq)
        if (x, y) == (n - 1, m - 1) and step >= 4:
            return dist
        for i in options[dir]:
            newx, newy = x + chx[i], y + chy[i]
            if (i != dir and step < 4) or (i == dir and step == 10):
                continue
            new_step = step + 1 if i == dir else 1
            if (
                0 <= newx < n
                and 0 <= newy < m
                and dist + graph[newx][newy] < visited[(newx, newy, i, new_step)]
            ):
                heapq.heappush(pq, (dist + graph[newx][newy], newx, newy, i, new_step))
                visited[(newx, newy, i, new_step)] = dist + graph[newx][newy]
    return -1


def main():
    with open("input", "r") as f:
        graph = []
        for l in f.readlines():
            l = l.strip()
            if l:
                graph.append([int(c) for c in l])
        print(solve(graph))


main()
