import numpy as np


def day09(inp):
    board = np.array([list(row) for row in inp.splitlines()])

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

    while True:
        missings = board == '.'
        missing_count = missings.sum()
        for pos in zip(*missings.nonzero()):
            # check which tiles are valid here
            valid_tiles = {}
            for tile, deltas_now in deltas.items():
                found_neighb_count = 0
                for delta in deltas_now:
                    new_pos = pos + delta
                    if (new_pos < [0, 0]).any() or (board.shape <= new_pos).any():
                        # out of bounds
                        break
                    neighb = board[tuple(new_pos)]
                    if neighb == '#':
                        break
                    if neighb in deltas:
                        # check if reverse connectivity is OK
                        if not any((new_pos + delta == pos).all() for delta in deltas[neighb]):
                            # mismatch
                            break
                    if neighb in deltas:
                        # we have an actual potential connectivity, not a missing tile
                        found_neighb_count += 1
                else:
                    # all deltas were OK for this tile
                    valid_tiles[tile] = found_neighb_count

            if len(valid_tiles) == 1:
                # only one candidate
                board[pos] = next(iter(valid_tiles))
                continue
            for tile, found_neighb_count in valid_tiles.items():
                # more than one candidate but one of them has full connectivity
                if found_neighb_count == 2:
                    board[pos] = tile

        if (board == '.').sum() == missing_count:
            # we're done deducing
            break

    print('\n'.join([''.join(row) for row in board]))

    part1 = 0
    for i, j in zip(*np.isin(board, list(costs)).nonzero()):
        tile = board[i, j]
        part1 += costs[tile] * (1 + i + 1000*j).item()

    # pre-process loose ends: teleport from one known tile to the last along a thread
    portals = {}  # start pos -> (end pos, end delta)
    for i, j in zip(*(board == '.').nonzero()):
        for dx, dy in (1, 0), (0, 1), (-1, 0), (0, -1):
            delta_start = np.array([dx, dy])
            pos_start = [i, j] + delta_start

            if (pos_start < [0, 0]).any() or (board.shape <= pos_start).any():
                continue
            if tuple(pos_start) in portals:
                # already seen the other end
                continue
            if board[tuple(pos_start)] not in deltas:
                # not an entry to a portal
                continue
            if not any((delta == -delta_start).all() for delta in deltas[board[tuple(pos_start)]]):
                # incompatible entry tile direction
                continue

            pos = pos_start - delta_start
            delta = delta_start
            while True:
                next_pos = pos + delta
                if board[tuple(next_pos)] == '.':
                    if not (pos == pos_start).all():
                        # then it's more than one tile in length, register portal
                        portals[tuple(pos_start)] = pos, delta
                        portals[tuple(pos)] = pos_start, -delta_start
                        #print(f'{pos_start} -> {pos} at {delta}')
                        #print(f'{pos} -> {pos_start} at {-delta_start}')
                        #print(next_pos, pos_start)
                    break
                pos = next_pos
                    
                delta = next(
                    new_delta
                    for new_delta in deltas[board[tuple(pos)]]
                    if not (new_delta == -delta).all()
                )

    def backtrack():
        # undo earlier path choices until we can continue with a valid tile set
        while True:
            last_pos, last_delta = path[-1]
            new_tile = next(options[-1], None)
            if new_tile is None:
                # out of options, pop back
                board[tuple(last_pos)] = '.'
                path.pop()
                options.pop()
                continue

            # check if next new_tile to check is compatible
            delta_match_index = [
                (next_delta == -last_delta).all()
                for next_delta in deltas[new_tile]
            ]
            if delta_match_index == [False, False]:
                # new tile is not a match, try again with new tile in same position
                # (e.g. trying to continue "->" with "F")
                continue

            # else new tile is a match to continue
            # delta_match_index has exactly 1 True
            # we need the other one to continue the walk
            new_pos = last_pos
            board[tuple(new_pos)] = new_tile
            new_delta = deltas[new_tile][delta_match_index.index(False)]
            #print('backtracking end...', new_pos, last_delta, new_delta)

            return new_pos, new_delta

    options = []  # list of tile iterators for each missing piece
    path = []  # list of (pos, direction) tuples to keep track of the walk
    start = pos = np.array([0, 0])  # F corner tile for sure
    delta = np.array([0, 1])
    while True:
        # print(pos, delta)
        # print('\n'.join([''.join(row) for row in board]), end='\n\n')
        # input()
        next_pos = pos + delta
        if (next_pos == start).all():
            # we might be done
            if not (board == '.').sum():
                # we might be done
                current = start
                delta = np.array([0, 1])
                seens = {tuple(current)}
                while True:
                    next_pos = current + delta
                    if tuple(next_pos) in seens:
                        # we've looped around
                        break
                    current = next_pos
                    seens.add(tuple(current))
                    delta = next(
                        new_delta
                        for new_delta in deltas[board[tuple(current)]]
                        if not (new_delta == -delta).all()
                    )
                if len(seens) != (board != '#').sum():
                    # we're not done yet
                    pos, delta = backtrack()
                    continue

                # we're done
                print()
                print('\n'.join([''.join(row) for row in board]), end='\n\n')
                part2 = 0
                it = np.nditer(board, flags=['multi_index'])
                for tile in it:
                    if tile == '#':
                        continue
                    i, j = it.multi_index
                    part2 += costs[tile.item()] * (1 + i + 1000*j)
                return part1, part2
            else:
                # closed loop but not all tiles accounted for
                pos, delta = backtrack()
                continue

        if (next_pos < [0, 0]).any() or (board.shape <= next_pos).any():
            # we've walked off the edge
            pos, delta = backtrack()
            continue

        next_tile = board[tuple(next_pos)]

        if next_tile == '#':
            # we've hit a wall
            pos, delta = backtrack()
            continue

        if next_tile in deltas:
            # check if we can walk there (if tile is compatible)
            if all((next_delta != -delta).any() for next_delta in deltas[next_tile]):
                pos, delta = backtrack()
                continue

            # keep walking along known-good non-missing tile
            for next_delta in deltas[next_tile]:
                if (next_delta == -delta).all():
                    # we're looking for the other delta
                    continue
                delta = next_delta
                pos = next_pos
                break
            continue

        if tuple(next_pos) in portals:
            # come out the other end to speed up walking
            pos, delta = portals[tuple(next_pos)]
            continue

        # we've hit a new missing tile at next_pos
        options.append(iter(deltas))
        while True:
            tile = next(options[-1])
            if all((next_delta != -delta).any() for next_delta in deltas[tile]):
                # wrong kind of tile here
                continue
            break

        # orient along new tile and try to step in next iteration
        for next_delta in deltas[tile]:
            if (next_delta == -delta).all():
                # we're looking for the other delta
                continue
            delta = next_delta
            break

        pos = next_pos
        path.append((pos, delta))
        board[tuple(pos)] = tile


if __name__ == "__main__":
    testinp = open('day09.testinp').read()
    print(day09(testinp))
    inp = open('day09.inp').read()
    print(day09(inp))
