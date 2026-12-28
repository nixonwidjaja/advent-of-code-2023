def solve(plan):
    x = y = area = border = 0
    walk = {"R": (0, 1), "L": (0, -1), "U": (-1, 0), "D": (1, 0)}
    dirs = "RDLU"
    for _, _, color in plan:
        dir = dirs[int(color[-1])]
        steps = int(color[:-1], 16)
        dx, dy = walk[dir]
        newx, newy = x + dx * steps, y + dy * steps
        area += x * newy - newx * y
        border += steps
        x, y = newx, newy
    return abs(area) // 2 + border // 2 + 1


def main():
    with open("input", "r") as f:
        plan = []
        for l in f.readlines():
            l = l.strip()
            if l:
                dir, steps, color = l.split()
                plan.append((dir, int(steps), color.strip("()#")))
        print(solve(plan))


main()
