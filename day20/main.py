from collections import deque
from enum import IntEnum


class Pulse(IntEnum):
    LOW = 0
    HIGH = 1


class FlipFlop:
    def __init__(self):
        self.state = False

    def receive(self, _, pulse):
        if pulse == Pulse.LOW:
            self.state = not self.state
            return Pulse.HIGH if self.state else Pulse.LOW
        return None


class Conjunction:
    def __init__(self):
        self.state = {}

    def receive(self, source, pulse):
        self.state[source] = pulse
        return Pulse.LOW if all(self.state.values()) else Pulse.HIGH


def solve(modules):
    comps = {}
    for name, (type, _) in modules.items():
        if type == "%":
            comps[name] = FlipFlop()
        elif type == "&":
            comps[name] = Conjunction()
    for name, (_, dests) in modules.items():
        for d in dests:
            con = comps.get(d, None)
            if isinstance(con, Conjunction):
                con.receive(name, Pulse.LOW)
    L, H = 1000, 0
    for k in range(1, 20000):
        q = deque([("broadcaster", Pulse.LOW)])
        while q:
            name, pulse = q.popleft()
            if name not in modules:
                continue
            for nx in modules[name][1]:
                if nx == "mg" and pulse == Pulse.HIGH:
                    print(name, pulse, k)
                comp = comps.get(nx, None)
                if pulse == Pulse.LOW:
                    L += 1
                else:
                    H += 1
                if comp is None:
                    continue
                new_pulse = comp.receive(name, pulse)
                if new_pulse is not None:
                    q.append((nx, new_pulse))
    print(L * H)


def main():
    with open("input", "r") as f:
        modules = {}
        for l in f.readlines():
            l = l.strip()
            if l:
                name, dests = l.split(" -> ")
                type = ""
                if name[0] in "%&":
                    type, name = name[0], name[1:]
                modules[name] = (type, dests.split(", "))
        solve(modules)


main()
