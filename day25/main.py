from collections import defaultdict, Counter, deque
import random


def solve(graph):
    def bfs(start, end):
        parent = {start: None}
        q = deque([start])
        while q:
            now = q.popleft()
            if now == end:
                break
            for nx in graph[now]:
                if nx not in parent:
                    parent[nx] = now
                    q.append(nx)
        paths = []
        now = end
        while parent[now] is not None:
            paths.append(tuple(sorted((now, parent[now]))))
            now = parent[now]
        return paths

    visited = set()

    def dfs(now):
        visited.add(now)
        count = 1
        for nx in graph[now]:
            if nx not in visited:
                count += dfs(nx)
        return count

    nodes = list(graph.keys())
    counter = Counter()
    for _ in range(500):
        start, end = random.sample(nodes, 2)
        counter.update(bfs(start, end))
    for k, _ in counter.most_common(3):
        a, b = k
        graph[a].remove(b)
        graph[b].remove(a)
    ans = 1
    for n in graph:
        if n not in visited:
            ans *= dfs(n)
    print(ans)


def main():
    with open("input", "r") as f:
        graph = defaultdict(set)
        for l in f.readlines():
            l = l.strip()
            if l:
                name, others = l.split(": ")
                for other in others.split():
                    graph[name].add(other)
                    graph[other].add(name)
        solve(graph)


main()
