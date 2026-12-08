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
	input_regex = re.compile(r"(?P<loc>\w+) is (?:(?P<type_at>at) (?P<abs>\d+,\d+)|(?P<rel>[+-]\d+,[+-]\d+) (?P<type_from>from) (?P<other>\w+)|(?P<type_between>between) (?P<between>\w+ and \w+))")
	with io.open(filename, mode = 'r') as file:
		input = file.read()
	coordinates = {}
	relative = {}
	dependents = {}
	for instruction in input_regex.finditer(input):
		location = instruction["loc"]
		match instruction["type_at"] or instruction["type_from"] or instruction["type_between"]:
			case "at":
				y, x = (int(v) for v in instruction["abs"].split(","))
				coordinates[location] = y, x
			case "from":
				dy, dx = (int(v) for v in instruction["rel"].split(","))
				other = instruction["other"]
				relative[location] = "from", other, dy, dx
				dependents.setdefault(other, []).append(location)
			case "between":
				first, second = instruction["between"].split(" and ")
				relative[location] = "between", first, second
				dependents.setdefault(first, []).append(location)
				dependents.setdefault(second, []).append(location)
	shovel_found = False
	while not shovel_found:
		for parent in dependents:
			if parent in coordinates:
				break
		else:
			break
		y, x = coordinates[parent]
		for child in dependents.pop(parent):
			match relative[child]:
				case "from", _, dy, dx:
					coordinates[child] = y + dy, x + dx
				case "between", parent_a, parent_b:
					other = parent_b if parent == parent_a else parent_a
					if other in coordinates:
						other_y, other_x = coordinates[other]
						coordinates[child] = (y + other_y) // 2, (x + other_x) // 2
				case error:
					print(error)
			if child == "SHOVEL" and child in coordinates:
				shovel_found = True
				break
	print("Part 1: {}".format(",".join(map(str, coordinates["SHOVEL"]))))

def part2(filename):
	print("Part 2: {}".format())

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	# part2(filename)
