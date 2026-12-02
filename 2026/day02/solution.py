pattern = 'roygbv'
PATTERN_LEN = len(pattern)
d = dict(zip(pattern, range(PATTERN_LEN)))

def parse(text: str):
    return list(text.strip())

def walk(program):
    result = 0
    pos = 0
    for waypoint in program:
        dist = d[waypoint] - d[pattern[pos]]
        if dist <= 0:
            dist += PATTERN_LEN

        result += dist
        pos = (pos + dist) % PATTERN_LEN

    return result

def rearrange(program):
    # count all occurrences of each waypoint
    counters = dict()
    for waypoint in program:
        counters[waypoint] = counters.get(waypoint, 0) + 1

    new_program = []

    pattern_rearranged = pattern[0] + pattern[::-1][:-1]

    for waypoint in pattern_rearranged:
        new_program += [waypoint] * counters.get(waypoint, 0)

    return new_program

def part1(text: str) -> int:
    program = parse(text)
    return walk(program)

def part2(text: str) -> int:
    program = parse(text)
    program = rearrange(program)
    return walk(program)
