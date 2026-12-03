import itertools

def parse(text: str):
    return [list(line) for line in text.split('\n') if line]

def print_map(map):
    for line in map:
        print(''.join(line))

def get_trees(map):
    return [(i, j) for i in range(len(map)) for j in range(len(map[i])) if map[i][j] == '#']

def can_make_square(a, b, trees, n_rows):
    assert a[0] == b[0]
    dist = abs(a[1] - b[1])

    for delta in (a[0] - dist, a[0] + dist):
        if delta < 0 or delta >= n_rows:
            continue
        for c, d in itertools.combinations(filter(lambda t: t[0] == delta, trees), 2):
            if abs(c[1] - d[1]) == dist and (a[1] == c[1] and b[1] == d[1]) or (a[1] == d[1] and b[1] == c[1]):
                res = tuple(sorted([a, b, c, d]))
                return res

    return None

def count_squares(trees, n_rows):
    result = set()

    for line_no in range(n_rows):
        for a, b in itertools.combinations(filter(lambda t: t[0] == line_no, trees), 2):
            square = can_make_square(a, b, trees, n_rows)
            if square:
                result.add(square)
    
    return len(result)

def part1(text: str) -> int:
    map = parse(text)
    trees = get_trees(map)
    result = count_squares(trees, len(map))
    return result

def count_squares_rotated(trees):
    result = 0

    for t1 in trees:
        for t2 in trees: 
            if t1 == t2:
                continue

            # turn right 90 degrees
            dx = t2[0] - t1[0]
            dy = t2[1] - t1[1]
            if (t2[0] + dy, t2[1] - dx) in trees and (t1[0] + dy, t1[1] - dx) in trees: 
                result += 1 

    return result // 4

def part2(text: str) -> int:
    map = parse(text)
    trees = set(get_trees(map))
    result = count_squares_rotated(trees)
    return result
