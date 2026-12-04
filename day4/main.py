import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	masks = dict(zip("roygbv?", (roygbv := [2**x for x in range(6)]) + [sum(roygbv)]))
	total = 0
	for line in io.open(filename, mode = 'r').readlines():
		for i in range(1, len(line)):
			if all(functools.reduce(operator.and_, (masks[c] for c in same_pos)) for same_pos in itertools.zip_longest(*itertools.batched(line.strip(), i), fillvalue="?")):
				total += i
				break
	print("Part 1: {}".format(total))

def part2(filename):
	masks = dict(zip("roygbv?", (roygbv := [2**x for x in range(6)]) + [sum(roygbv)]))
	total = 0
	line = io.open(filename, mode = 'r').read().replace("\n", "")
	for i in range(1, len(line)):
		if all(functools.reduce(operator.and_, (masks[c] for c in same_pos)) for same_pos in itertools.zip_longest(*itertools.batched(line.strip(), i), fillvalue="?")):
			total += i
			break
	print("Part 2: {}".format(total))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
