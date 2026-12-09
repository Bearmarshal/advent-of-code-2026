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

def part1(filename):
	board = tilemap.TileMap([list(line.strip()) for line in io.open(filename, mode = 'r').readlines() if line])
	connects_from = { posdir.NORTH: "7|F", posdir.EAST: "J-7", posdir.SOUTH: "J|L", posdir.WEST: "L-F" }
	resolved_positions = []
	unchecked_positions = [position for position in board.positions() if board[position] == "."]
	while unchecked_positions:
		position = unchecked_positions.pop(0)
		if board[position] != ".":
			continue
		must_connect = []
		may_connect = []
		for direction in posdir.NORTH, posdir.EAST, posdir.SOUTH, posdir.WEST:
			match board.get(position + direction):
				case trace if trace and trace in connects_from[direction]:
					must_connect.append(direction)
				case ".":
					may_connect.append(direction)
		if len(must_connect) == 2 or len(must_connect) + len(may_connect) == 2:
			first, second, *_ = *must_connect, *may_connect
			trace, = (c for c in connects_from[-first] if c in connects_from[-second])
			board[position] = trace
			resolved_positions.append(position)
			unchecked_positions += [position + direction for direction in may_connect]
	trace_costs = { "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13 }
	print_time = 0
	for position in board.positions():
		if (trace := board[position]) not in ".#":
			print_time += trace_costs[trace] * (1000 * position.x + position.y + 1)
	print("Part 1: {}".format(print_time))

def part2(filename):
	print("Part 2: {}".format())

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	# part2(filename)
