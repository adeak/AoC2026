def source_index(target_index, seed_len):
    """Find where a target index originally came from in the last step."""
    # step 0: set index [0, seed_len)
    # step 1: set index [seed_len, seed_len] from index [0, 1]
    # step 2: set index [seed_len +  1, seed_len + 1 + 2  - 1] from index [1, 2] reversed
    # step 3: set index [seed_len +  3, seed_len + 3 + 3  - 1] from index [2, 4] reversed
    #             index [seed_len +  3, seed_len + 6      - 1] from index [2, 4] reversed
    # step 4: set index [seed_len +  6, seed_len + 6 + 4  - 1] from index [3, 6] reversed
    #             index [seed_len +  6, seed_len + 10     - 1] from index [3, 6] reversed
    # step 5: set index [seed_len + 10, seed_len + 10 + 5 - 1] from index [4, 8] reversed
    #             index [seed_len + 10, seed_len + 15     - 1] from index [4, 8] reversed
    # ...
    # step k: set index [seed_len + k*(k-1)/2, seed_len + k*(k-1)/2 + k - 1] from index [k-1, 2*(k-1)] reversed
    #
    # so if index pwd_i came from step k:
    #
    #   seed_len + k*(k-1)/2 <= pwd_i <= seed_len + k*(k-1)/2 + k - 1
    #   seed_len + k*(k-1)/2 <= pwd_i <= seed_len + (k - 1)*k/2 + (k - 1)
    #   seed_len + k*(k-1)/2 <= pwd_i <= seed_len + (k - 1)*(k/2 + 1)
    #   seed_len + k*(k-1)/2 <= pwd_i <= seed_len + (k - 1)*(k + 2)/2
    #   seed_len + k*(k-1)/2 <= pwd_i <= seed_len + 1/2*(k^2 + k - 2)
    #   k^2 - k <= 2*(pwd_i - seed_len) <= k^2 + k - 2
    #
    #   check k around k0 = sqrt(2*(pwd_i - seed_len)) to find match
    #
    # offset along block: pwd_i - seed_len - k*(k-1)/2
    # input block: indices [k-1, 2*(k-1)] reversed
    #              index 2*(k-1) - offset
    #              index 2*(k-1) - pwd_i + seed_len + k*(k-1)/2
    #              index 2*(k-1) + k*(k-1)/2 - pwd_i + seed_len
    #              index (k - 1)*(k + 4)/4 - pwd_i + seed_len
    # now only need to apply until seed hit
    k0 = round((2*(target_index - seed_len))**0.5)
    k = max(j for j in range(k0 - 3, k0 + 4) if j*(j-1)/2 <= target_index - seed_len)
    source_index = (k - 1)*(k + 4)/2 - target_index + seed_len
    return int(source_index)


def day08(inp, part2=False):
    dat = inp.splitlines()

    seed, pwd_start, pwd_len = [line.split()[-1] for line in dat]
    pwd_start, pwd_len = map(int, [pwd_start, pwd_len])
    pwd_start -= 1  # 0-based index

    if part2:
        pwd_start += 100000000000000

    pwd = []
    for i in range(pwd_start, pwd_start + pwd_len):
        index = i
        while index >= len(seed):
            index = source_index(index, len(seed))
        pwd.append(seed[index])
    result = ''.join(pwd)

    return result


if __name__ == "__main__":
    testinp = open('day08.testinp').read()
    print(day08(testinp), day08(testinp, part2=True))
    inp = open('day08.inp').read()
    print(day08(inp), day08(inp, part2=True))
