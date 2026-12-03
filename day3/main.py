import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	trees = {(y_max := y, x) for y, line in enumerate(io.open(filename, mode = 'r').readlines()) for x, tile in enumerate(line) if tile == "#"}
	num_squares = 0
	for y, x in trees:
		for delta in range(1, y_max - y + 1):
			if (y + delta, x) in trees and (y, x + delta) in trees and (y + delta, x + delta) in trees:
				num_squares += 1
	print("Part 1: {}".format(num_squares))

def part2(filename):
	trees = {(y_max := y, x) for y, line in enumerate(io.open(filename, mode = 'r').readlines()) for x, tile in enumerate(line) if tile == "#"}
	num_squares = 0
	for y, x in trees:
		for delta in range(1, y_max - y + 1):
			for delta2 in range(x + 1):
				if (y + delta, x - delta2) in trees and (y + delta2, x + delta) in trees and (y + delta + delta2, x + delta - delta2) in trees:
					num_squares += 1
	print("Part 2: {}".format(num_squares))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
