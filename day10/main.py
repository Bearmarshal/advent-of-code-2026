import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
import aoclib.posdir as posdir
import aoclib.tilemap as tilemap

N = posdir.NORTH
E = posdir.EAST
S = posdir.SOUTH
W = posdir.WEST

def part1(filename):
	regions = io.open(filename, mode = 'r').read().split("\n\n")
	region_maps = [tilemap.TileMap([list(line.strip()) for line in region.split("\n") if line]) for region in regions]
	total = 1
	for region in region_maps:
		robots = []
		shelters = []
		for x in region.x_dim:
			for y in region.y_dim:
				position = posdir.Position(y, x)
				match region[position]:
					case "@":
						robots.append(position)
					case "S":
						shelters.append(position)
		region_total = 0
		for i in range(len(robots)):
			# print(region.a_star(robots[i], shelters[i]))
			region_total += len(region.a_star(robots[i], shelters[i],
			                                  neighbours=lambda region, position: [neighbour for direction in posdir.CardinalDirection if region.get((neighbour := position + direction), "#") != "#"])) - 1
		total *= region_total
	print("Part 1: {}".format(total))

def part2(filename):
	print("Part 2: {}".format())

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	# part2(filename)
