from collections import Counter


def day11(inp):
    lines = inp.splitlines()

    acc = 2026  # part 1
    intervals = Counter([(float('-inf'), float('inf'))])  # part 2, interval -> multiplicity
    for line in lines:
        instr = line.split(' = ')[-1]
        if 'if' not in instr:
            if 'acc + ' in instr:
                delta = int(instr.removeprefix('acc + '))
                sign = 1
            else:
                delta = int(instr.removesuffix(' - acc'))
                sign = -1
            acc = sign*acc + delta
            intervals = Counter({
                (sign*start + delta, sign*end + delta)[::sign]: multiplicity
                for (start, end), multiplicity in intervals.items()
            })
        else:
            head, cond = instr.split(' if ')
            if 'acc + ' in head:
                delta = int(head.removeprefix('acc + '))
                sign = 1
            else:
                delta = int(head.removesuffix(' - acc'))
                sign = -1

            threshold = int(cond.rsplit(maxsplit=1)[-1])

            # part 1 part
            if '<' in cond:
                acc = acc if acc >= threshold else sign*acc + delta
            else:
                acc = acc if acc <= threshold else sign*acc + delta

            # part 2 part
            next_intervals = Counter()
            for (start, end), multi in intervals.items():
                if '<' in cond:
                    # condition is acc < threshold
                    if end < threshold:
                        next_intervals[(sign*start + delta, sign*end + delta)[::sign]] += multi
                    elif start >= threshold:
                        next_intervals[(start, end)] += multi
                    else:
                        # need to split
                        next_intervals[(threshold, end)] += multi
                        next_intervals[(sign*start + delta, sign*(threshold - 1) + delta)[::sign]] += multi
                else:
                    # condition is acc > threshold
                    if start > threshold:
                        next_intervals[(sign*start + delta, sign*end + delta)[::sign]] += multi
                    elif end <= threshold:
                        next_intervals[(start, end)] += multi
                    else:
                        # need to split
                        next_intervals[(start, threshold)] += multi
                        next_intervals[(sign*(threshold + 1) + delta, sign*end + delta)[::sign]] += multi
            intervals = next_intervals

    part1 = acc
    part2 = sum(multi for (start, end), multi in intervals.items() if start <= 2026 <= end)
    return part1, part2


if __name__ == "__main__":
    testinp = open('day11.testinp').read()
    print(*day11(testinp))
    inp = open('day11.inp').read()
    print(*day11(inp))
