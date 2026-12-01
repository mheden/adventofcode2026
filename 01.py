from utils import puzzlefile, puzzlenum, slurp, unpack, assert_eq
from collections import Counter
import math


def part1(s):
    c = Counter(unpack(s))
    return math.prod(int(value) for value, _ in c.most_common(3))


def part2(s):
    c = Counter(unpack(s))
    return math.prod(int(value) for value, _ in c.most_common()[-3:])


puzzledata = slurp(puzzlefile(__file__))
testdata = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

print(f"#--- Day {puzzlenum(__file__)}.1: <name>:", end=" ")

assert_eq(part1(testdata), 186276)
print(part1(puzzledata))

print(f"#--- Day {puzzlenum(__file__)}.2: <name>:", end=" ")

assert_eq(part2(testdata), 193050)
print(part2(puzzledata))
