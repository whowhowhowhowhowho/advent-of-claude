def parse(text: str):
    return [int(line) for line in text.splitlines() if line]

def most_common_ids(l):
    d = {}
    for i in l:
        d[i] = d.get(i, 0) + 1
    return sorted(d.items(), key=lambda t: t[1], reverse=True)

def multiply_ids(ids):
    result = 1
    for i in ids:
        result *= i[0]
    return result

def part1(text: str) -> int:
    l = parse(text)
    ids = most_common_ids(l)[:3]
    return multiply_ids(ids)

def part2(text: str) -> int:
    l = parse(text)
    ids = most_common_ids(l)[-3:]
    return multiply_ids(ids)
