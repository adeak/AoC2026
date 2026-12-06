from collections import defaultdict
from copy import deepcopy
from itertools import cycle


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
        next_pos = pos[0] + 1, pos[1] + 1  # position of next corner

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

    # part 2: transform the grid with reference coordinate system around lights 1, 2 and 3
    if testinp:
        target = 7
        expected_ref_poses = [
            [11, 20],
            [10, 22],
            [12, 20],
        ]
    else:
        target = 2026
        expected_ref_poses = [
            [47, 30],
            [29, 59],
            [56, 35],
        ]

    for flip_xy in False, True:
        if flip_xy:
            for key, coord in coords.items():
                coords[key] = coord[::-1]
        for _ in range(4):
            # rotate coords by 90 degrees at the end
            origin = coords[1]
            ref_poses = [coords[i] for i in range(1, 4)]
            ref_deltas = [
                [ref_poses[ind1][0] - ref_poses[ind2][0], ref_poses[ind1][1] - ref_poses[ind2][1]]
                for ind1, ind2 in [(1, 0), (2, 0)]
            ]
            expected_deltas = [
                [expected_ref_poses[ind1][0] - expected_ref_poses[ind2][0], expected_ref_poses[ind1][1] - expected_ref_poses[ind2][1]]
                for ind1, ind2 in [(1, 0), (2, 0)]
            ]
            if ref_deltas == expected_deltas:
                # we've got a match
                x = coords[target][0] - origin[0] + expected_ref_poses[0][0]
                y = coords[target][1] - origin[1] + expected_ref_poses[0][1]
                part2 = f'{x},{y}'
                return part1, part2

            # rotate by 90 degrees around `origin`
            for key, coord in coords.items():
                coord_shifted = coord[0] - origin[0], coord[1] - origin[1]
                coord_rotated = -coord_shifted[1], coord_shifted[0]
                coords[key] = coord_rotated[0] + origin[0], coord_rotated[1] + origin[1]


if __name__ == "__main__":
    testinp = open('day06.testinp').read()
    print(*day06(testinp, testinp=True))
    inp = open('day06.inp').read()
    print(*day06(inp))
