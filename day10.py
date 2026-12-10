from collections import defaultdict
from itertools import count

import numpy as np


def day10(inp):
    blocks = inp.strip().split('\n\n')

    result = 1
    for block in blocks:
        board = np.array([list(row) for row in block.splitlines()])
        # assume that robots are always compartmentalised

        robots = set(zip(*(board == '@').nonzero()))
        shelters = set(zip(*(board == 'S').nonzero()))
        tiles = set(zip(*(board != '#').nonzero()))  # includes robots and shelters

        all_steps = 0
        for robot in robots:
            edges = {robot}
            seens = {robot}
            for step in count(1):
                next_edges = set()
                for edge in edges:
                    x, y = edge
                    for dx, dy in (1, 0), (0, 1), (-1, 0), (0, -1):
                        next_edge = x + dx, y + dy
                        if next_edge in seens:
                            continue
                        if next_edge not in tiles:
                            continue
                        if next_edge in shelters:
                            # done
                            break
                        next_edges.add(next_edge)
                        seens.add(next_edge)
                    else:
                        continue
                    # done
                    break
                else:
                    edges = next_edges
                    continue
                # done
                break
            all_steps += step
        result *= all_steps

    return result


def day10b(inp):
    blocks = inp.strip().split('\n\n')

    result = 1
    for block in blocks:
        board = np.array([list(row) for row in block.splitlines()])
        # assume that robots are always compartmentalised

        robots = tuple(zip(*(board == '@').nonzero()))
        shelters = set(zip(*(board == 'S').nonzero()))
        tiles = set(zip(*(board != '#').nonzero()))  # includes robots and shelters

        # BFS won't fit in memory, do A*
        # preprocessing: store maze distance from each shelter
        distances = {}
        edges = set(shelters)
        for step in count(0):
            next_edges = set()
            for edge in edges:
                distances[edge] = step
                x, y = edge
                for dx, dy in (1, 0), (0, 1), (-1, 0), (0, -1):
                    next_edge = x + dx, y + dy
                    if next_edge in distances:
                        continue
                    if next_edge not in tiles:
                        continue
                    next_edges.add(next_edge)
            if not next_edges:
                # we're done
                break
            edges = next_edges

        def heuristic(poses):
            # estimate distance from poses to shelters
            # has to be a lower bound, so take highest maze distance
            return max(distances[pos] for pos in poses)

        edges = {robots}
        comefrom = {}
        costs = defaultdict(lambda: np.inf)
        costs[robots] = 0
        cost_guesses = defaultdict(lambda: np.inf)
        cost_guesses[robots] = heuristic(robots)
        while edges:
            edge = min(edges, key=cost_guesses.get)
            edges.remove(edge)

            if set(edge) == shelters:
                # we're done with this block
                steps = 0
                current = edge
                while current in comefrom:
                    current = comefrom[current]
                    steps += 1
                print(steps)
                result *= steps
                break

            # edge is a tuple of robot coord pairs
            for dx, dy in (1, 0), (0, 1), (-1, 0), (0, -1):
                next_edge = tuple(
                    (x + dx, y + dy) if (x + dx, y + dy) in tiles else (x, y)
                    for x, y in edge
                )
                tentative_cost = costs[edge] + 1
                if tentative_cost < costs[next_edge]:
                    comefrom[next_edge] = edge
                    costs[next_edge] = tentative_cost
                    cost_guesses[next_edge] = tentative_cost + heuristic(next_edge)
                    if next_edge not in edges:
                        edges.add(next_edge)

    return result


if __name__ == "__main__":
    testinp = open('day10.testinp').read()
    print(day10(testinp), day10b(testinp))
    inp = open('day10.inp').read()
    print(day10(inp), day10b(inp))
