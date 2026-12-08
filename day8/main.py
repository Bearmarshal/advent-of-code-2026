import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	m = re.match(r"Seed: (?P<seed>\w+)\nPassword start: (?P<start>\d+)\nPassword length: (?P<length>\d+)\n", io.open(filename, mode = 'r').read())
	string = m["seed"]
	start = int(m["start"]) - 1
	length = int(m["length"])
	for c in itertools.count():
		if len(string) >= start + length:
			break
		letters = string[c:2 * c + 1][::-1]
		string = string + letters
	print("Part 1: {}".format(string[start:start + length]))

def part2(filename):
	m = re.match(r"Seed: (?P<seed>\w+)\nPassword start: (?P<start>\d+)\nPassword length: (?P<length>\d+)\n", io.open(filename, mode = 'r').read())
	string = m["seed"]
	start = int(m["start"]) - 1 + 100000000000000
	length = int(m["length"])
	string_length = len(string)
	password_indices = list(range(start, start + length))
	for c in itertools.count(1):
		string_length += c
		if string_length >= start + length:
			break
	for c in range(c, 0, -1):
		for i in range(len(password_indices)):
			if (idx := password_indices[i]) in range(string_length - c, string_length):
				password_indices[i] = c - 1 + string_length - 1 - idx
		string_length -= c
	print("Part 2: {}".format("".join(string[idx] for idx in password_indices)))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
