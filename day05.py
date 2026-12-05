from itertools import count


def day05(inp):
    buttons = inp.split()

    numbers = set()  # every seen number
    next_displays = {'0'}  # display states to start from for the next button press
    for button_presses in count(1):
        displays = next_displays
        next_displays = set()
        for display in displays:
            display = str(display)
            for button in buttons:
                # button turns `display` into `next_display`
                label = button[1:-1]
                if label == 'bksp':
                    next_display = display[:-1]
                    if not next_display:
                        next_display = '0'
                elif label == 'oct':
                    next_display = oct(int(display))[2:]
                elif '->' in label:
                    old, new = label.split('->')
                    next_display = display.replace(old, new)
                elif label.startswith('*'):
                    factor = int(label[1:])
                    next_display = str(int(display) * factor)
                elif label.startswith('/'):
                    factor = int(label[1:])
                    next_display = str(int(display) // factor)
                else:
                    if display == '0':
                        next_display = label
                    else:
                        next_display = display + label

                if len(next_display) > 4:
                    # no new display, nothing to do
                    continue

                next_displays.add(int(next_display))

        next_displays -= numbers
        if not next_displays:
            # we're all out of states
            break

        numbers |= next_displays
        displays = next_displays

        if button_presses == 3:
            # part 1
            numbers_part1 = numbers.copy()

    part1 = sum(numbers_part1)
    part2 = sum(numbers)
    return part1, part2


if __name__ == "__main__":
    testinp = open('day05.testinp').read()
    print(*day05(testinp))
    inp = open('day05.inp').read()
    print(*day05(inp))
