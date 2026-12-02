import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	print("Part 1: {}".format(sum(((b - a - 1) % 6 + 1 for a, b in itertools.pairwise(map(ord, "0" + io.open(filename, mode = 'r').read().strip().translate(str.maketrans("roygbv", "012345"))))))))

def part2(filename):
	print("Part 2: {}".format(6 * (colours := collections.Counter(io.open(filename, mode = 'r').read().strip())).total() - len(list(itertools.dropwhile(lambda c: c not in colours, "oygbv")))))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
