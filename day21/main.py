def solve(graph, start):
    n, m = len(graph), len(graph[0])
    points = set([start])
    next_points = set()
    chx = (0, 0, 1, -1)
    chy = (1, -1, 0, 0)
    for k in range(327):
        for x, y in points:
            for i in range(4):
                newx, newy = x + chx[i], y + chy[i]
                xx, yy = (newx % n + n) % n, (newy % m + m) % m
                if graph[xx][yy] == ".":
                    next_points.add((newx, newy))
        points = next_points
        if k % 131 == 64:
            print(len(points))
        next_points = set()


def main():
    with open("input", "r") as f:
        graph = []
        start = None
        for l in f.readlines():
            l = l.strip()
            if l:
                if "S" in l:
                    start = (len(graph), l.index("S"))
                graph.append(l.replace("S", "."))
        solve(graph, start)


main()
