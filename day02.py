def day02(inp, part2=False):
    dat = inp.strip()

    codes = dict(zip('roygbv', range(6)))
    instrs = [codes[c] for c in dat]

    if part2:
        # take largest delta choices first
        order = [0, 5, 4, 3, 2, 1]
        # (using Counter would take the same amount of time)
        instrs = sorted(instrs, key=order.index)

    kind = pos = 0
    for next_kind in instrs:
        if next_kind > kind:
            delta = next_kind - kind
        else:
            delta = next_kind - kind + len(codes)

        pos += delta
        kind = next_kind

    result = pos
    return result


if __name__ == "__main__":
    testinp = open('day02.testinp').read()
    testinp2 = open('day02.testinp2').read()
    print(day02(testinp), day02(testinp2, part2=True))
    inp = open('day02.inp').read()
    print(day02(inp), day02(inp, part2=True))
