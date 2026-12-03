from collections import defaultdict
from itertools import chain

import numpy as np


def day03(inp, part2=False):
    board = np.array([list(row) for row in inp.splitlines()])

    corners = board == '#'

    by_rows = defaultdict(set)  # row index -> set of all trees
    trees = set()
    for ind in list(zip(*corners.nonzero())):
        by_rows[ind[0]].add(ind)
        trees.add(ind)

    squares = 0
    for row, row_inds in by_rows.items():
        # `row` belongs to "lower left" corner
        # `current_row_inds` are the trees in this row
        current_row_inds = sorted(row_inds)

        # `second_row_candidates` belongs to "lower right" corner candidates
        # in addition to the same row as the "lower left" corner
        if part2:
            second_row_candidate_inds = by_rows.keys() - set(range(row + 1))
        else:
            # don't consider additional rows, only the same row as "lower left"
            second_row_candidate_inds = []

        for tree_index in range(len(current_row_inds)):
            # `first` is the "lower left" corner
            first, *rest = current_row_inds[tree_index:]
            # `second_candidates` are the trees in this row "to the right"
            # and any tree in rows `second_row_candidate_inds`
            second_candidates = chain(rest, *(by_rows[i] for i in second_row_candidate_inds))
            for second in second_candidates:
                delta_x = second[0] - first[0]
                delta_y = second[1] - first[1]
                if delta_y <= 0:
                    # `first` can't be a "lower left" corner
                    continue

                third = second[0] - delta_y, second[1] + delta_x
                fourth = first[0] - delta_y, first[1] + delta_x
                if not {third, fourth} <= trees:
                    # not a square
                    continue

                squares += 1

    result = squares
    return result


if __name__ == "__main__":
    testinp = open('day03.testinp').read()
    testinp2 = open('day03.testinp2').read()
    print(day03(testinp), day03(testinp2, part2=True))
    inp = open('day03.inp').read()
    print(day03(inp), day03(inp, part2=True))
