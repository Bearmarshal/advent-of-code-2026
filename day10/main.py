import collections
import functools
import io
import itertools
import operator
import os
import queue
import re
import sys

from dataclasses import dataclass, field
from typing import Any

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

@dataclass(order=True)
class AStarItem:
	cost_heuristic: int
	heuristic: int
	item: Any=field(compare=False)

def neighbours(region, robots):
	return [tuple( adjacent if region.get(adjacent := position + direction, "#") != "#" else position for position in robots ) for direction in (N, W, S, E)]

def heuristic(robots, shelters):
	return max(robot.get_manhattan_distance(shelter) for robot, shelter in zip(robots, shelters))

def part2(filename):
	regions = io.open(filename, mode = 'r').read().split("\n\n")
	region_maps = [tilemap.TileMap([list(line.strip()) for line in region.split("\n") if line]) for region in regions]
	total = 1
	for region in region_maps:
		robots_list = []
		shelters_list = []
		for x in region.x_dim:
			for y in region.y_dim:
				position = posdir.Position(y, x)
				match region[position]:
					case "@":
						robots_list.append(position)
					case "S":
						shelters_list.append(position)
		robots = *robots_list,
		shelters = *shelters_list,
		
		open_set = queue.PriorityQueue()
		cost_heuristic = heuristic(robots, shelters)
		open_set.put(AStarItem(cost_heuristic, cost_heuristic, (robots, 0, [robots])))
		closed_set = {}
		while open_set.qsize():
			prioritised_item = open_set.get()
			positions, distance, accumulated = prioritised_item.item
			if positions == shelters:
				total *= len(accumulated) - 1
				break
			if positions in closed_set:
				continue
			closed_set[positions] = accumulated
			for neighbour in neighbours(region, positions):
				if neighbour not in closed_set:
					new_distance = distance + 1
					remaining_heuristic = heuristic(neighbour, shelters)
					open_set.put(AStarItem(new_distance + remaining_heuristic, remaining_heuristic, (neighbour, new_distance, accumulated + [neighbour])))
	print("Part 2: {}".format(total))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
