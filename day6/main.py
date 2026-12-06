import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from aoclib.posdir import Position

def part1(filename):
	lines = io.open(filename, mode = 'r').readlines()
	lights = {}
	for line in lines:
		light, neighbours = line.strip().split("-")
		light_neighbours = {int(neighbour) for neighbour in neighbours.split(",")}
		lights.setdefault(int(light), set()).update(light_neighbours)
		for neighbour in light_neighbours:
			lights.setdefault(neighbour, set()).add(int(light))
	grid_width = int(len(lights) ** 0.5)
	sorted_lights = list(sorted(lights, key=lambda l: len(lights[l])))
	lights_parity = (set(), set())
	floodfill = {(sorted_lights[0], 0)}
	while floodfill:
		light, parity = floodfill.pop()
		if light in lights_parity[parity]: continue
		lights_parity[parity].add(light)
		floodfill |= {(neighbour, 1 - parity) for neighbour in lights[light]}
	current_light = sorted_lights[0]
	common = lights[current_light]
	for _ in range(grid_width // 2):
		for light in lights_parity[0]:
			if light == current_light: continue
			if len(new_common := lights[light] ^ common) == 2:
				current_light = light
				common = new_common
				break
	print("Part 1: {}".format(current_light))

def part2(filename):
	lines = io.open(filename, mode = 'r').readlines()
	lights = {}
	for line in lines:
		light, neighbours = line.strip().split("-")
		light_neighbours = {int(neighbour) for neighbour in neighbours.split(",")}
		lights.setdefault(int(light), set()).update(light_neighbours)
		for neighbour in light_neighbours:
			lights.setdefault(neighbour, set()).add(int(light))
	grid_width = int(len(lights) ** 0.5)
	sorted_lights = list(sorted(lights, key=lambda l: (len(lights[l]), l)))
	lights_parity = (set(), set())
	floodfill = {(sorted_lights[0], 0)}
	while floodfill:
		light, parity = floodfill.pop()
		if light in lights_parity[parity]: continue
		lights_parity[parity].add(light)
		floodfill |= {(neighbour, 1 - parity) for neighbour in lights[light]}
	subsquares = {}
	for light in lights_parity[0]:
		for neighbours in itertools.combinations(lights[light], 2):
			for other_light in lights_parity[0]:
				if other_light > light and set(neighbours) <= lights[other_light]:
					n0, n1 = sorted(neighbours)
					subsquare = ((light, n0), (other_light, n1))
					subsquares.setdefault((light, n0), []).append(subsquare)
					subsquares.setdefault((light, n1), []).append(subsquare)
					subsquares.setdefault((other_light, n0), []).append(subsquare)
					subsquares.setdefault((other_light, n1), []).append(subsquare)
	grid = [[None for _ in range(grid_width)] for _ in range(grid_width)]
	first_corner_light = sorted_lights[0]
	vertical_neighbour, _ = sorted(lights[first_corner_light])
	left_edge = (first_corner_light, vertical_neighbour)
	top_subsquare = None
	grid[0][0] = first_corner_light
	grid[1][0] = vertical_neighbour
	for x in range(1, grid_width):
		top_subsquare, = (s for s in subsquares[left_edge] if s != top_subsquare)
		(p0_l0, p1_l0), (p0_l1, p1_l1) = top_subsquare
		if (p0_l0, p1_l0) == left_edge:
			right_edge = (p0_l1, p1_l1)
		elif (p0_l0, p1_l1) == left_edge:
			right_edge = (p0_l1, p1_l0)
		elif (p0_l1, p1_l0) == left_edge:
			right_edge = (p0_l0, p1_l1)
		elif (p0_l1, p1_l1) == left_edge:
			right_edge = (p0_l0, p1_l0)
		if x % 2:
			grid[1][x], grid[0][x] = right_edge
			top_edge = grid[1][x], grid[1][x - 1]
		else:
			grid[0][x], grid[1][x] = right_edge
			top_edge = grid[1][x - 1], grid[1][x]
		left_edge = right_edge

		subsquare = top_subsquare
		for y in range(2, grid_width):
			subsquare, = (s for s in subsquares[top_edge] if s != subsquare)
			(p0_l0, p1_l0), (p0_l1, p1_l1) = subsquare
			if (p0_l0, p1_l0) == top_edge:
				bottom_edge = p0_l1, p1_l1
			elif (p0_l0, p1_l1) == top_edge:
				bottom_edge = p0_l1, p1_l0
			elif (p0_l1, p1_l0) == top_edge:
				bottom_edge = p0_l0, p1_l1
			elif (p0_l1, p1_l1) == top_edge:
				bottom_edge = p0_l0, p1_l0
			if (x + y - 1) % 2:
				grid[y][x-1:x+1] = bottom_edge[::-1]
			else:
				grid[y][x-1:x+1] = bottom_edge
			top_edge = bottom_edge
	known_pos = {1: Position(47, 30), 2: Position(29, 59), 3: Position(56,35)}
	grid_pos = {id: Position(y, x) for y in range(grid_width) for x in range(grid_width) if (id := grid[y][x]) in known_pos or id == 2026}
	delta_known = {id: known_pos[id] - known_pos[1] for id in known_pos if id != 1}
	delta_grid = {id: grid_pos[id] - grid_pos[1] for id in grid_pos if id != 1}
	mirror_rotations = [((ty, (0, tx)) if ty[0] else (ty, (tx, 0))) for ty in ((1, 0), (0, 1), (-1, 0), (0, -1)) for tx in (-1, 1)]
	for transform in mirror_rotations:
		if all(delta_grid[id] * transform == delta_known[id] for id in delta_known):
			true_2026_pos = known_pos[1] + delta_grid[2026] * transform
			break
	print("Part 2: {}".format(",".join(map(str, true_2026_pos))))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
