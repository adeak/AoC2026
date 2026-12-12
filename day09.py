from itertools import count

import numpy as np

deltas = {
    '|': [np.array([-1,  0]), np.array([ 1, 0])],
    '-': [np.array([ 0, -1]), np.array([ 0, 1])],
    'F': [np.array([ 0,  1]), np.array([ 1, 0])],
    '7': [np.array([ 0, -1]), np.array([ 1, 0])],
    'L': [np.array([ 0,  1]), np.array([-1, 0])],
    'J': [np.array([ 0, -1]), np.array([-1, 0])],
}
costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}


def get_loop_length(pos, board):
    length = 0
    start = pos
    pos = pos.copy()
    tile = board[tuple(pos)]
    delta = deltas[tile][0]
    for length in count(1):
        pos += delta
        if (pos == start).all():
            break
        try:
            tile = board[tuple(pos)]
        except KeyError:
            return None
        if tile == '.':
            return None
        delta = next(delta_now for delta_now in deltas[tile] if (delta_now != -delta).any())
    return length


def check_tile_validity(tile, pos, board):
    found_neighb_count = 0
    for delta in deltas[tile]:
        new_pos = pos + delta
        if (new_pos < [0, 0]).any() or (board.shape <= new_pos).any():
            # out of bounds
            break
        neighb = board[tuple(new_pos)]
        if neighb == '#':
            # hits a wall
            break
        if neighb not in deltas:
            # empty tile, no information
            continue
        # else we have a neighbouring tile along delta

        # check if reverse connectivity is OK
        if not any((new_pos + delta == pos).all() for delta in deltas[neighb]):
            # mismatch
            break

        # we have an actual potential connectivity, not a missing tile
        found_neighb_count += 1
    else:
        # all deltas were OK for this tile
        # but also check if any non-delta directions are incompatible
        for delta in [1, 0], [0, 1], [-1, 0], [0, -1]:
            if any((d == delta).all() for d in deltas[tile]):
                # already checked, no contradiction
                continue
            new_pos = pos + np.array(delta)
            if (new_pos < [0, 0]).any() or (board.shape <= new_pos).any():
                # out of bounds, no contradiction
                continue
            neighb = board[tuple(new_pos)]
            if neighb not in deltas:
                # empty tile, no contradiction
                continue
            # problem if this neighb connects into `pos` from the back
            if any((-d == delta).all() for d in deltas[neighb]):
                # contradiction
                break
        else:
            # no contradiction found
            return True, found_neighb_count
    return False, None


def day09(inp, part2=False):
    board = np.array([list(row) for row in inp.splitlines()])

    while True:
        missings = board == '.'
        missing_count = missings.sum()
        for pos in zip(*missings.nonzero()):
            # check which tiles are valid here
            valid_tiles = {}
            for tile in deltas:
                is_valid, neighb_count = check_tile_validity(tile, pos, board)
                if is_valid:
                    valid_tiles[tile] = neighb_count

            if len(valid_tiles) == 1:
                # only one candidate
                board[pos] = next(iter(valid_tiles))
                continue
            for tile, found_neighb_count in valid_tiles.items():
                if found_neighb_count == 2:
                    # more than one candidate but one of them has full connectivity
                    board[pos] = tile
                    break
            else:
                if part2 and len(valid_tiles) == 2:
                    # try to exclude one of the valid tiles by stepping one more
                    tile_exclude = None
                    for tile in valid_tiles:
                        board_now = board.copy()
                        board_now[pos] = tile
                        delta = next(
                            delta
                            for delta in deltas[tile]
                            if board_now[tuple(pos + delta)] == '.'
                        )
                        next_pos = pos + delta
                        for other_tile in deltas:
                            is_valid, _ = check_tile_validity(other_tile, next_pos, board_now)
                            if is_valid:
                                # we can't exclude this tile unless there's a small loop now
                                board_now_2 = board_now.copy()
                                board_now_2[tuple(next_pos)] = other_tile
                                loop_length = get_loop_length(next_pos, board_now_2)
                                if loop_length is None or loop_length == board.size:
                                    # no exclusion, this neighbour is valid
                                    break
                        else:
                            # there was no valid neighbour for this tile, exclude
                            tile_exclude = tile
                            break
                    if tile_exclude is not None:
                        tile, = valid_tiles.keys() - {tile_exclude}
                        board[pos] = tile

        if (board == '.').sum() == missing_count:
            # we're done deducing
            break

    #print('\n'.join([''.join(row) for row in board]), end='\n\n')

    result = 0
    for i, j in zip(*np.isin(board, list(costs)).nonzero()):
        tile = board[i, j]
        result += costs[tile] * (1 + i + 1000*j).item()

    return result


if __name__ == "__main__":
    testinp = open('day09.testinp').read()
    print(day09(testinp), day09(testinp, part2=True))
    inp = open('day09.inp').read()
    print(day09(inp), day09(inp, part2=True))
