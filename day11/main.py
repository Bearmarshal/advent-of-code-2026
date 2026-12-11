import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

def part1(filename):
	print("Part 1: {}".format(exec("\n".join(line.strip() + (" else acc" if "if" in line else "") for line in io.open(filename, mode = 'r').readlines()), locals := { "acc": 2026 }) or locals["acc"]))

def part2(filename):
	print("Part 2: {}".format())

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	# part2(filename)
