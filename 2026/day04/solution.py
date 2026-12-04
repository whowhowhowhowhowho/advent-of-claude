COLORS = "roygbv"

def parse(text: str):
    return [line for line in text.split('\n') if line]

def combinations(length: int):
    # iterative backtracking: idx holds the COLORS index chosen at each position
    if length == 0:
        yield ""
        return
    idx = [0]
    while idx:
        if idx[-1] == len(COLORS):
            # this position is exhausted, backtrack and advance the previous one
            idx.pop()
            if idx:
                idx[-1] += 1
        elif len(idx) == length:
            yield "".join(COLORS[i] for i in idx)
            idx[-1] += 1
        else:
            idx.append(0)

def brute(line: str):
    # brute force

    def match(ins):
        for i in range(len(line)):
            i_ins = i % len(ins)
            c = line[i]
            if c != '?' and c != ins[i_ins]:
                return False
        return True

    for ins_len in range(1, len(line) + 1):
        for ins in combinations(ins_len):
            if match(ins):
                return ins_len
    
    assert False

def min_period(code: str) -> int:
    # smallest p where every residue class mod p holds at most one known color
    # '?' are ignored
    for p in range(1, len(code) + 1):
        if all(len({c for c in code[r::p] if c != '?'}) <= 1 for r in range(p)):
            return p
    return len(code)

def part1(text: str) -> int:
    lines = parse(text)
    return sum(map(brute, lines))

def part2(text: str) -> int:
    return min_period("".join(parse(text)))
