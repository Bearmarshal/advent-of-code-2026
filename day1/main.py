import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	print("Part 1: {}".format(functools.reduce(operator.mul, map(operator.itemgetter(0), collections.Counter(map(int, io.open(filename, mode = 'r').readlines())).most_common(3)))))

def part2(filename):
	print("Part 2: {}".format(functools.reduce(operator.mul, map(operator.itemgetter(0), itertools.islice(reversed(collections.Counter(map(int, io.open(filename, mode = 'r').readlines())).most_common()), 3)))))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
