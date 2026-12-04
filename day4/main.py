import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	print("Part 1: {}".format(sum((i for i in range(1, len(line)) if all(functools.reduce(operator.and_, (masks[c] for c in same_pos)) for same_pos in itertools.zip_longest(*itertools.batched(line.strip(), i), fillvalue="?"))).__next__() for line, masks in itertools.zip_longest(io.open(filename, mode = 'r').readlines(), (), fillvalue=dict(zip("roygbv?", [2**x for x in range(6)] + [sum(2**x for x in range(6))]))))))

def part2(filename):
	print("Part 2: {}".format(sum((i for i in range(1, len(line)) if all(functools.reduce(operator.and_, (masks[c] for c in same_pos)) for same_pos in itertools.zip_longest(*itertools.batched(line.strip(), i), fillvalue="?"))).__next__() for line, masks in [(io.open(filename, mode = 'r').read().replace("\n", ""), dict(zip("roygbv?", [2**x for x in range(6)] + [sum(2**x for x in range(6))])))])))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
