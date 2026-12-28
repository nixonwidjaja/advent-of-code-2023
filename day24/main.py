from itertools import combinations
from z3 import Real, Solver, sat


def solve(stones, low, high):
    count = 0
    for a, b in combinations(stones, 2):
        (pxa, pya, _), (vxa, vya, _) = a
        (pxb, pyb, _), (vxb, vyb, _) = b
        if vxb * vya - vxa * vyb == 0:
            continue
        t = (vyb * (pxa - pxb) - vxb * (pya - pyb)) / (vxb * vya - vxa * vyb)
        u = (pxa - pxb + vxa * t) / vxb
        x, y = pxa + vxa * t, pya + vya * t
        if t >= 0 and u >= 0 and low <= x <= high and low <= y <= high:
            count += 1
    print(count)


def solve2():
    x, y, z = Real("x"), Real("y"), Real("z")
    vx, vy, vz = Real("vx"), Real("vy"), Real("vz")
    t1, t2, t3 = Real("t1"), Real("t2"), Real("t3")
    s = Solver()
    s.add(x + vx * t1 == 315268300752660 - 11 * t1)
    s.add(y + vy * t1 == 284016300325583 + 23 * t1)
    s.add(z + vz * t1 == 407533418983227 - 52 * t1)
    s.add(x + vx * t2 == 393927681060873 - 239 * t2)
    s.add(y + vy * t2 == 429508206398995 - 271 * t2)
    s.add(z + vz * t2 == 348027409734393 - 115 * t2)
    s.add(x + vx * t3 == 279975598233486 - 37 * t3)
    s.add(y + vy * t3 == 285305766984543 - 9 * t3)
    s.add(z + vz * t3 == 322446398749056 - 83 * t3)
    if s.check() == sat:
        print(s.model())


def main():
    with open("input", "r") as f:
        stones = []
        for l in f.readlines():
            l = l.strip()
            if l:
                pos, vel = l.split(" @ ")
                pos = tuple(int(c) for c in pos.split(","))
                vel = tuple(int(c) for c in vel.split(","))
                stones.append((pos, vel))
        # solve(stones, 7, 27)
        solve(stones, 200000000000000, 400000000000000)
        solve2()


main()
