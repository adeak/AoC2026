from collections import defaultdict
from copy import deepcopy


def day06(inp):
    dat = inp.splitlines()

    conns = defaultdict(set)
    for line in dat:
        source, targets = line.split('-')
        targets = set(targets.split(','))
        conns[source] |= targets
        for target in targets:
            conns[target].add(source)

    conns_now = deepcopy(conns)
    while True:
        # find corners and walk along edge: neighbours with 3 connections
        corners = set()
        edges = set()
        for conn, targets in conns_now.items():
            if len(targets) == 2:
                corners.add(conn)
            elif len(targets) == 3:
                edges.add(conn)

        stack = corners
        seens = set()
        while stack:
            seens |= stack
            stack = {
                target
                for conn in stack
                for target in conns_now[conn]
                if target in edges - seens
            }

        # now `seens` contains all edges, strip off a layer
        for seen in seens:
            del conns_now[seen]
        for targets in conns_now.values():
            targets -= seens

        if len(conns_now) == 1:
            # we only have the middle one left
            part1 = next(iter(conns_now))
            break

    part2 = None
    return part1, part2


if __name__ == "__main__":
    testinp = open('day06.testinp').read()
    print(*day06(testinp))
    inp = open('day06.inp').read()
    print(*day06(inp))
