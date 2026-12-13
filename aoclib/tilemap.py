import collections
from dataclasses import dataclass, field
import queue
from typing import Any, Self
from collections.abc import Callable, Sequence

from .posdir import *

@dataclass(order=True)
class AStarItem:
	cost_heuristic: int
	heuristic: int
	item: Any=field(compare=False)

type EnclosingTileMap[T] = TileMap[T]

class TileMap[T]:
	def __init__(self, map_items: Sequence[Sequence[T]]):
		self.map = map_items
		self.y_dim = range(len(self.map))
		self.x_dim = range(len(self.map[0]))

	def __getitem__(self, position: Position) -> T:
		if position not in self:
			raise IndexError
		return self.map[position.y][position.x]

	def get(self, position: Position, default: T = None) -> T | None:
		if position not in self:
			return default
		return self.map[position.y][position.x]

	def __setitem__(self, position: Position, value: T):
		if position not in self:
			raise IndexError
		self.map[position.y][position.x] = value
	
	def __contains__(self, position: Position):
		return position.y in self.y_dim and position.x in self.x_dim
	
	def positions(self):
		return (Position(y, x) for y in self.y_dim for x in self.x_dim)
	
	def neighbours(self, position: Position, directions: Sequence[Direction] = (NORTH, EAST, SOUTH, WEST)):
		return (position + direction for direction in directions if position + direction in self)
	
	def get_tile(self: Self, position: Position):
		if position not in self:
			raise IndexError
		return self.MapTile(self, position)
	
	def tiles(self):
		return (self.MapTile(self, position) for position in self.positions())
	
	def find_tiles(self, value: T):
		return (self.MapTile(self, position) for position in self.positions() if self[position] == value)
	
	def bfs[A](self,
			start: Position,
			end: Position,
			neighbours: Callable[[Self, Position], Sequence[Position]] = lambda self, position: [neighbour for direction in CardinalDirection if (neighbour := position + direction) in self],
			accumulator: Callable[[Self, Position, A], A] = lambda self, position, accumulated: accumulated + [position],
			initial_acc: Callable[[Self, Position], A] = lambda self, start: [start]) -> A | None:
		open_set = collections.deque([(start, initial_acc(self, start))])
		closed_set = {}
		while open_set:
			position, accumulated = open_set.popleft()
			if position == end:
				return accumulated
			if position in closed_set:
				continue
			closed_set[position] = accumulated
			for neighbour in neighbours(self, position):
				if neighbour not in closed_set:
					open_set.append((neighbour, accumulator(self, neighbour, accumulated)))
		return None
	
	def a_star[A](self,
			start: Position,
			end: Position,
			neighbours: Callable[[Self, Position], Sequence[Position]] = lambda self, position: [neighbour for direction in CardinalDirection if (neighbour := position + direction) in self],
			heuristic: Callable[[Self, Position, Position], int] = lambda self, position, end: position.get_manhattan_distance(end),
			cost: Callable[[Self, Position, Position], int] = lambda self, position, neighbour: 1,
			accumulator: Callable[[Self, Position, A], A] = lambda self, position, accumulated: accumulated + [position],
			initial_acc: Callable[[Self, Position], A] = lambda self, start: [start]) -> A | None:
		open_set = queue.PriorityQueue()
		cost_heuristic = heuristic(self, start, end)
		open_set.put(AStarItem(cost_heuristic, cost_heuristic, (start, 0, initial_acc(self, start))))
		closed_set = {}
		while open_set.qsize():
			prioritised_item = open_set.get()
			position, distance, accumulated = prioritised_item.item
			if position == end:
				return accumulated
			if position in closed_set:
				continue
			closed_set[position] = accumulated
			for neighbour in neighbours(self, position):
				if neighbour not in closed_set:
					new_distance = distance + cost(self, position, neighbour)
					remaining_heuristic = heuristic(self, neighbour, end)
					open_set.put(AStarItem(new_distance + remaining_heuristic, remaining_heuristic, (neighbour, new_distance, accumulator(self, neighbour, accumulated))))
		return None
	
	def directional_a_star[A](self,
			entry_dir: Direction,
			start: Position,
			end: Position,
			exit_dir: Direction,
			neighbours: Callable[[Self, Direction, Position], Sequence[tuple[Direction, Position]]] = lambda self, in_dir, position: [(direction, neighbour) for direction in CardinalDirection if direction != in_dir and (neighbour := position + direction) in self],
			heuristic: Callable[[Self, Direction, Position, Position, Direction], int] = lambda self, in_dir, position, end, exit_dir: position.get_manhattan_distance(end),
			cost: Callable[[Self, Direction, Position, Direction], int] = lambda self, in_dir, position, out_dir: 1,
			accumulator: Callable[[Self, Direction, Position, Direction, A], A] = lambda self, in_dir, position, out_dir, accumulated: accumulated + [(in_dir, position)],
			initial_acc: Callable[[Self, Direction, Position], A] = lambda self, entry_dir, start: []) -> A | None:
		open_set = queue.PriorityQueue()
		cost_heuristic = heuristic(self, entry_dir, start, end, exit_dir)
		open_set.put(AStarItem(cost_heuristic, cost_heuristic, (entry_dir, start, 0, initial_acc(self, entry_dir, start))))
		closed_set = {}
		while open_set.qsize():
			prioritised_item = open_set.get()
			in_dir, position, distance, accumulated = prioritised_item.item
			if position == None:
				return accumulated
			if position == end:
				final_distance = distance + cost(self, in_dir, position, exit_dir)
				open_set.put(AStarItem(final_distance, 0, (None, None, final_distance, accumulator(self, in_dir, position, exit_dir, accumulated))))
				continue
			if (in_dir, position) in closed_set:
				continue
			closed_set[(in_dir, position)] = accumulated
			for neighbour_in_dir, neighbour in neighbours(self, in_dir, position):
				if (neighbour_in_dir, neighbour) not in closed_set:
					new_distance = distance + cost(self, in_dir, position, -neighbour_in_dir)
					remaining_heuristic = heuristic(self, neighbour_in_dir, neighbour, end, exit_dir)
					open_set.put(AStarItem(new_distance + remaining_heuristic, remaining_heuristic, (neighbour_in_dir, neighbour, new_distance, accumulator(self, in_dir, position, -neighbour_in_dir, accumulated))))
		return None
	
	def find_all_shortest_paths(self,
			start: Position,
			end: Position,
			neighbours: Callable[[Self, Position], Sequence[Position]] = lambda self, position: [neighbour for direction in CardinalDirection if (neighbour := position + direction) in self]) -> list[list[Position]]:
		open_set = collections.deque([(start, [start])])
		path_length = None
		paths = []
		while open_set:
			position, accumulated = open_set.popleft()
			if path_length is not None and len(accumulated) > path_length:
				continue
			if position == end:
				path_length = len(accumulated)
				paths.append(accumulated)
				continue
			for neighbour in neighbours(self, position):
				if neighbour not in accumulated:
					open_set.append((neighbour, accumulated + [neighbour]))
		return paths

	class MapTile:
		def __init__(self: Self, tile_map: EnclosingTileMap[T], position: Position):
			self.map = tile_map
			self.position = position

		def __eq__(self, other: Self):
			return self.map == other.map and self.position == other.position
		
		def __hash__(self):
			return self.position.__hash__()

		def __contains__(self, value: T):
			return self.map[self.position] == value

		def __str__(self: Self):
			return f"{self.position}=[{self.get()}]"
		
		def __repr__(self: Self):
			return f"MapTile{self.__str__()}"

		def get(self: Self):
			return self.map[self.position]
		
		def neighbours(self: Self, directions: Sequence[Direction] = (NORTH, EAST, SOUTH, WEST)):
			return (self.map.get_tile(neighbour_position) for neighbour_position in self.map.neighbours(self.position, directions))
