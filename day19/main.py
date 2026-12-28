def solve(workflows, parts):
    paths = []

    def choose(part, default):
        if default in ("A", "R"):
            return default
        return process(part, default)

    def process(part, now):
        rules, default = workflows[now]
        for v, s, n, d in rules:
            if s == "<" and part[v] < n:
                return choose(part, d)
            elif s == ">" and part[v] > n:
                return choose(part, d)
        return choose(part, default)

    def finish(default, path):
        if default in ("A", "R"):
            return default == "A"
        return dfs(default, path)

    def dfs(now, path):
        rules, default = workflows[now]
        for v, s, n, d in rules:
            path.append((v, s, n))
            if finish(d, path):
                paths.append(path.copy())
            path.pop()
            rs = ">=" if s == "<" else "<="
            path.append((v, rs, n))
        if finish(default, path):
            paths.append(path.copy())
        for _ in rules:
            path.pop()

    dfs("in", [])
    ans = 0
    for path in paths:
        hi = dict.fromkeys("xmas", 4000)
        lo = dict.fromkeys("xmas", 1)
        for v, s, n in path:
            if s == "<":
                hi[v] = min(hi[v], n - 1)
            elif s == ">":
                lo[v] = max(lo[v], n + 1)
            elif s == "<=":
                hi[v] = min(hi[v], n)
            elif s == ">=":
                lo[v] = max(lo[v], n)
        total = 1
        for k in lo:
            total *= hi[k] - lo[k] + 1
        ans += total
    print(ans)


def main():
    with open("input", "r") as f:
        workflows = {}
        parts = []
        for l in f.readlines():
            l = l.strip()
            if not l:
                continue
            name, body = l.strip("}").split("{")
            if name:
                *conds, default = body.split(",")
                rules = []
                for c in conds:
                    cond, target = c.split(":")
                    rules.append((cond[0], cond[1], int(cond[2:]), target))
                workflows[name] = (rules, default)
            else:
                parts.append({p[0]: int(p[2:]) for p in body.split(",")})
        solve(workflows, parts)


main()
