from collections import Counter
import math


def day01(inp):
    dat = inp.splitlines()

    counter = Counter(map(int, dat))
    most_commons = [key for key, _ in counter.most_common()]

    part1 = math.prod(most_commons[:3])
    part2 = math.prod(most_commons[-3:])

    return part1, part2


if __name__ == "__main__":
    testinp = open('day01.testinp').read()
    print(*day01(testinp))
    inp = open('day01.inp').read()
    print(*day01(inp))
