from collections import defaultdict

import sympy as sym


def day07(inp, testinp=False):
    lines = inp.splitlines()

    poses = {}  # node -> (x, y)
    betweens = defaultdict(set)  # node -> set of (other1, other2)
    deltas = defaultdict(set)  # node -> set of (other, deltax, deltay)
    # note: graphlib.TopologicalSorter doesn't help because sometimes hints are used in reverse
    for line in lines:
        if 'is at' in line:
            node, pos = line.split(' is at ')
            poses[node] = tuple(map(int, pos.split(',')))
        elif 'is between' in line:
            node, others = line.split(' is between ')
            others = others.split(' and ')
            betweens[node].add(tuple(others))
        else:
            node, _, delta, _, other = line.split()
            deltas[node].add((other, *map(int, delta.split(','))))

    while True:
        counts = len(poses), len(betweens), len(deltas)
        for node, all_others in list(betweens.items()):
            for other1, other2 in list(all_others):
                drop_rule = True
                if other1 in poses and other2 in poses:
                    x1, y1 = poses[other1]
                    x2, y2 = poses[other2]
                    poses[node] = (x1 + x2) // 2, (y1 + y2) // 2
                elif node in poses and other2 in poses:
                    x, y = poses[node]
                    x2, y2 = poses[other2]
                    poses[other1] = 2*x - x2, 2*y - y2
                elif node in poses and other1 in poses:
                    x, y = poses[node]
                    x1, y1 = poses[other1]
                    poses[other2] = 2*x - x1, 2*y - y1
                else:
                    drop_rule = False
                if drop_rule:
                    all_others.remove((other1, other2))
            if not betweens[node]:
                del betweens[node]

        for node, all_delta_infos in list(deltas.items()):
            for other, dx, dy in list(all_delta_infos):
                drop_rule = True
                if other in poses:
                    x0, y0 = poses[other]
                    poses[node] = x0 + dx, y0 + dy
                elif node in poses:
                    x, y = poses[node]
                    poses[other] = x - dx, y - dy
                else:
                    drop_rule = False
                if drop_rule:
                    all_delta_infos.remove((other, dx, dy))
            if not deltas[node]:
                del deltas[node]

        if (len(poses), len(betweens), len(deltas)) == counts:
            # we're done preprocessing
            break

    # part1 is done at this point, but might as well use part2 for this as well
    #part1 = '{},{}'.format(*poses['SHOVEL'])

    # part 2 is a pain in the ass, solve all equations together
    # append underscore to node names not to clash with sympy magic
    part1_pos = [None, None]
    part2_pos = [None, None]
    for index in range(2):
        equations = []
        variables = set()
        for node, pos in poses.items():
            equations.append(f'{node}_ - {pos[index]}')
            variables.add(node)
        for node, all_others in betweens.items():
            for other1, other2 in all_others:
                equations.append(f'{node}_ - {other1}_/2 - {other2}_/2')
                variables |= {node, other1, other2}
        for node, all_delta_infos in deltas.items():
            for other, dx, dy in all_delta_infos:
                equations.append(f'{node}_ - {other}_ - {(dx, dy)[index]}')
                variables |= {node, other}
        res, = sym.solve(equations, [f'{var}_' for var in variables], dict=True)
        part1_pos[index] = res[sym.symbols('SHOVEL_')]
        part2_pos[index] = res.get(sym.symbols('X_'))

    part1 = '{},{}'.format(*part1_pos)
    part2 = '{},{}'.format(*part2_pos)

    return part1, part2


if __name__ == "__main__":
    testinp = open('day07.testinp').read()
    print(*day07(testinp, testinp=True))
    inp = open('day07.inp').read()
    print(*day07(inp))
