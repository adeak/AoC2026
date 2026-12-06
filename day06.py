from collections import defaultdict
from copy import deepcopy
from itertools import cycle

import numpy as np


def day06(inp, testinp=False):
    dat = inp.splitlines()

    conns = defaultdict(set)
    for line in dat:
        source, targets = line.split('-')
        source = int(source)
        targets = set(map(int, targets.split(',')))
        conns[source] |= targets
        for target in targets:
            conns[target].add(source)

    coords = {}
    corner = next(source for source, targets in conns.items() if len(targets) == 2)
    coords[corner] = (0, 0)
    prev_conns = None
    while True:
        pos = coords[corner]
        edge = next(iter(conns[corner]))
        # need to be careful: if this is not the first corner then we must start
        # with the appropriate delta to ensure congruity with the previous shell
        if prev_conns is not None:
            edge_edge = next(iter(target for target in prev_conns[edge] if len(prev_conns[target]) == 3))
            if coords[edge_edge][0] > pos[0]:
                # start along [1, 0], counter-clockwise
                deltas = cycle([(1, 0), (0, 1), (-1, 0), (0, -1)])
            else:
                # start along [0, 1], clockwise
                deltas = cycle([(0, 1), (1, 0), (0, -1), (-1, 0)])
        else:
            deltas = cycle([(1, 0), (0, 1), (-1, 0), (0, -1)])
        delta = next(deltas)
        # start from `corner` along edge oriented at `delta`
        while True:
            coords[edge] = pos[0] + delta[0], pos[1] + delta[1]
            pos = coords[edge]
            next_edges = {
                target
                for target in conns[edge]
                if len(conns[target]) <= 3
            } - coords.keys()
            if not next_edges:
                # we've wrapped around a full edge shell
                break
            if len(conns[edge]) == 2:
                # this was actually a corner node, turn
                delta = next(deltas)

            edge, = next_edges

        # find the next corner, start with delta of (1, 1)
        first_edges = list(conns[corner])
        next_corner, = (conns[first_edges[0]] & conns[first_edges[1]]) - {corner}
        pos = coords[corner]
        next_pos = pos[0] + 1, pos[1] + 1

        # now `coords` contains all edges, strip off a layer for faster logistics
        prev_conns = deepcopy(conns)
        for seen in coords:
            if seen in conns:
                del conns[seen]
        for conn in conns:
            conns[conn] -= coords.keys()

        if len(conns) == 1:
            # last corner is the middle one
            middle = next(iter(conns))
            break

        corner = next_corner
        coords[corner] = next_pos

    part1 = middle

    # part 2: construct the coordinates of light 2026 from (2 - 1) and (3 - 1) with origin at light 1
    if testinp:
        target = 7
        expected_ref_poses = np.array([
            [11, 20],
            [10, 22],
            [12, 20],
        ])
    else:
        target = 2026
        expected_ref_poses = np.array([
            [47, 30],
            [29, 59],
            [56, 35],
        ])

    target_pos = coords[target]
    ref_poses = np.array([coords[i] for i in range(1, 4)])
    basis = np.array([
        ref_poses[ind1] - ref_poses[ind2]
        for ind1, ind2 in [(1, 0), (2, 0)]
    ])
    # target_pos = ref_poses[0] + u*basis[0] + v*basis[1]
    # u*basis[0] + v*basis[1] = target_pos - ref_poses[0]
    # [u, v] @ basis = target_pos - ref_poses
    u, v = np.linalg.solve(basis.T, target_pos - ref_poses[0])

    # now convert to `expected_ref_poses` basis
    expected_basis = np.array([
        expected_ref_poses[ind1] - expected_ref_poses[ind2]
        for ind1, ind2 in [(1, 0), (2, 0)]
    ])
    expected_pos = (
        expected_ref_poses[0] + u*expected_basis[0] + v*expected_basis[1]
    ).round().astype(int)
    part2 = f'{expected_pos[0]},{expected_pos[1]}'

    return part1, part2


if __name__ == "__main__":
    testinp = open('day06.testinp').read()
    print(*day06(testinp, testinp=True))
    inp = open('day06.inp').read()
    print(*day06(inp))
