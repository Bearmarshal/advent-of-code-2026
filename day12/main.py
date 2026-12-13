import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from aoclib import tilemap, posdir

N, E, S, W = posdir.NORTH, posdir.EAST, posdir.SOUTH, posdir.WEST
NE, ES, SW, WN = frozenset((N, E)), frozenset((E, S)), frozenset((S, W)), frozenset((W, N))
all_directions = frozenset((N, E, S, W))
all_split_directions = frozenset((NE, ES, SW, WN))
shorthands = dict(zip((frozenset(directions) for directions in (
	(N, S),
	(E, W),
	(N, E),
	(E, S),
	(S, W),
	(W, N),
	(W, N, E),
	(N, E, S),
	(E, S, W),
	(S, W, N),
	(N, E, S, W),
	(NE, SW),
	(ES, WN),
	(),
)), "│─└┌┐┘┴├┬┤┼╲╱▒"))
shorthand_directions = { shorthand: connected for connected, shorthand in shorthands.items()}

def shorthand_neighbours(shorthand_map, in_dir, position):
	for direction in shorthand_directions[shorthand_map[position]]:
		if direction in all_split_directions:
			if in_dir not in direction:
				continue
			direction, = direction - {in_dir}
		elif direction == in_dir:
			continue
		neighbour_shorthand = shorthand_map.get((neighbour := position + direction), "▒")
		neighbour_connections = shorthand_directions[neighbour_shorthand]
		neighbour_in_dir = -direction
		if neighbour_in_dir in neighbour_connections:
			yield neighbour_in_dir, neighbour
		if frozenset((neighbour_in_dir, direction.right())) in neighbour_connections:
			yield neighbour_in_dir, neighbour
		if frozenset((neighbour_in_dir, direction.left())) in neighbour_connections:
			yield neighbour_in_dir, neighbour

def part1(filename):
	with io.open(filename, mode = "r") as infile:
		input = infile.read().split("\n\n\n")
	mundane_rooms = {}
	recursive_rooms = {}
	room_connections = [{} for i in range(9)]
	room_shorthands = [{} for i in range(9)]
	for room_definition in input:
		header, recursive, mundane = room_definition.split("\n\n")
		_, room, _ = header.split("\"")
		mundane_map = tilemap.TileMap([list(line.strip()) for line in mundane.split("\n") if line])
		y_max = mundane_map.y_dim.stop
		x_max = mundane_map.x_dim.stop
		doors = { 
			N: posdir.Position(0, x_max // 2),
			E: posdir.Position(y_max // 2, x_max - 1),
			S: posdir.Position(y_max - 1, x_max // 2),
			W: posdir.Position(y_max // 2, 0),
		}
		connections = {}
		for door_directions in itertools.combinations(all_directions, 2):
			in_door, out_door = map(doors.get, door_directions)
			if path := mundane_map.a_star(in_door, out_door,
			                              neighbours=lambda region, position: [neighbour for direction in posdir.CardinalDirection if region.get((neighbour := position + direction), "#") != "#"]):
				connections[frozenset(door_directions)] = len(path)
		room_connections[0][room] = connections
		not_dead_ends = functools.reduce(frozenset.union, connections, frozenset())
		if not_dead_ends == all_directions:
			match (NE in connections), (ES in connections):
				case True, False:
					room_shorthands[0][room] = shorthands[frozenset((NE, SW))]
				case False, True:
					room_shorthands[0][room] = shorthands[frozenset((ES, WN))]
				case _:
					room_shorthands[0][room] = shorthands[all_directions]
		else:
			room_shorthands[0][room] = shorthands[not_dead_ends]
		recursive_rooms[room] = tilemap.TileMap([list(line.strip()) for line in recursive.split("\n") if line])
		mundane_rooms[room] = mundane_map
	inner_rooms = [room_shorthands]
	for i in range(8):
		min_connection_cost = min(connection_cost for connections in room_connections[i].values() for connection_cost in connections.values())
		for room, recursive in recursive_rooms.items():
			outer_mundane = tilemap.TileMap([[room_shorthands[i][inner] for inner in line] for line in recursive.map])
			y_max = outer_mundane.y_dim.stop
			x_max = outer_mundane.x_dim.stop
			doors = { 
				N: posdir.Position(0, x_max // 2),
				E: posdir.Position(y_max // 2, x_max - 1),
				S: posdir.Position(y_max - 1, x_max // 2),
				W: posdir.Position(y_max // 2, 0),
			}
			connections = {}
			for door_directions in itertools.combinations(all_directions, 2):
				in_dir, out_dir = door_directions
				in_door = doors[in_dir]
				out_door = doors[out_dir]
				if length := outer_mundane.directional_a_star(in_dir, in_door, out_door, out_dir,
						neighbours=lambda shorthand_map, in_dir, position: [neighbour for neighbour in shorthand_neighbours(shorthand_map, in_dir, position)],
						heuristic=lambda shorthand_map, in_dir, position, end, exit_dir: (position.get_manhattan_distance(end) + 1) * min_connection_cost,
						cost=lambda shorthand_map, in_dir, position, out_dir: room_connections[i][recursive[position]][frozenset((in_dir, out_dir))],
						accumulator=lambda shorthand_map, in_dir, position, out_dir, accumulated: accumulated + room_connections[i][recursive[position]][frozenset((in_dir, out_dir))],
						initial_acc=lambda shorthand_map, entry_dir, start: 0
						):
					connections[frozenset(door_directions)] = length
			room_connections[i + 1][room] = connections
			not_dead_ends = functools.reduce(frozenset.union, connections, frozenset())
			if not_dead_ends == all_directions:
				match (NE in connections), (ES in connections):
					case True, False:
						room_shorthands[i + 1][room] = shorthands[frozenset((NE, SW))]
					case False, True:
						room_shorthands[i + 1][room] = shorthands[frozenset((ES, WN))]
					case _:
						room_shorthands[i + 1][room] = shorthands[all_directions]
			else:
				room_shorthands[i + 1][room] = shorthands[not_dead_ends]
	room = "T"
	recursive = recursive_rooms[room]
	outer_mundane = tilemap.TileMap([[room_shorthands[8][inner] for inner in line] for line in recursive.map])
	y_max = outer_mundane.y_dim.stop
	x_max = outer_mundane.x_dim.stop
	in_dir, out_dir = W, E
	in_door = posdir.Position(y_max // 2, 0)
	out_door = posdir.Position(y_max // 2, x_max - 1)
	length = outer_mundane.directional_a_star(in_dir, in_door, out_door, out_dir,
		neighbours=lambda shorthand_map, in_dir, position: [neighbour for neighbour in shorthand_neighbours(shorthand_map, in_dir, position)],
		heuristic=lambda shorthand_map, in_dir, position, end, exit_dir: (position.get_manhattan_distance(end) + 1) * min_connection_cost,
		cost=lambda shorthand_map, in_dir, position, out_dir: room_connections[8][recursive[position]][frozenset((in_dir, out_dir))],
		accumulator=lambda shorthand_map, in_dir, position, out_dir, accumulated: accumulated + room_connections[8][recursive[position]][frozenset((in_dir, out_dir))],
		initial_acc=lambda shorthand_map, entry_dir, start: 0
	) - 1
	print("Part 1: {}".format(length))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
