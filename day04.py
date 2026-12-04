def day04(inp, part2=False):
    dat = inp.splitlines()

    if part2:
        # single huge line
        dat = [''.join(dat)]

    total_cost = 0
    for line in dat:
        min_cost = float('inf')
        for length in range(1, len(line) + 1):
            # try to cover the pattern in `length` characters, costing `length` money
            seen_chars = {}
            for i, c in enumerate(line):
                if c == '?':
                    # wildcard, ignore
                    continue

                i_mod = i % length
                if i_mod not in seen_chars:
                    seen_chars[i_mod] = c
                elif seen_chars[i_mod] != c:
                    # mismatch, abort this length
                    break
            else:
                # we could cover the pattern
                min_cost = min(length, min_cost)
        total_cost += min_cost

    result = total_cost
    return result


if __name__ == "__main__":
    testinp = open('day04.testinp').read()
    testinp2 = open('day04.testinp2').read()
    print(day04(testinp), day04(testinp2, part2=True))
    inp = open('day04.inp').read()
    print(day04(inp), day04(inp, part2=True))
