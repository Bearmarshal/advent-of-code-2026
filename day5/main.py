import collections
import functools
import io
import itertools
import operator
import os
import re
import sys

def part1(filename):
	print("Part 1: {}".format(sum(set(functools.reduce(lambda num, button: button(num), buttons, 0) for buttons in itertools.chain(*(itertools.product(buttons, repeat=i + 1) for i, buttons in enumerate(itertools.repeat([((lambda num, v=int(apnd): 10 * num + v ) if apnd else (lambda num, v=int(mul): num * v ) if mul else (lambda num, v=int(div): num // v ) if div else (lambda num, frm=frm, to=to: int(str(num).replace(frm, to))) if frm or to else (lambda num: num // 10) if bksp else (lambda num: int(oct(num)[2:])) if octa else print(f"Error: {apnd=}, {mul=}, {div=}, {frm=}, {to=}, {bksp=}, {octa=}")) for apnd, mul, div, frm, to, bksp, octa in re.findall(r"\[(?:(?P<apnd>\d+)|\*(?P<mul>\d+)|/(?P<div>\d+)|(?P<frm>\d+)->(?P<to>\d+)|(?P<bksp>bksp)|(?P<octa>oct))\]", io.open(filename, mode = 'r').read())], 3))))))))

def part2(filename):
	print("Part 2: {}".format(sum(list(itertools.accumulate(itertools.repeat([((lambda num, v=int(apnd): 10 * num + v ) if apnd else (lambda num, v=int(mul): num * v ) if mul else (lambda num, v=int(div): num // v ) if div else (lambda num, frm=frm, to=to: int(str(num).replace(frm, to))) if frm or to else (lambda num: num // 10) if bksp else (lambda num: int(oct(num)[2:])) if octa else print(f"Error: {apnd=}, {mul=}, {div=}, {frm=}, {to=}, {bksp=}, {octa=}")) for apnd, mul, div, frm, to, bksp, octa in re.findall(r"\[(?:(?P<apnd>\d+)|\*(?P<mul>\d+)|/(?P<div>\d+)|(?P<frm>\d+)->(?P<to>\d+)|(?P<bksp>bksp)|(?P<octa>oct))\]", io.open(filename, mode = 'r').read())]), lambda numbers, buttons: (numbers[0].remove(number := next(iter(numbers[0]))) or numbers[0].update({new_number for button in buttons if (new_number := button(number)) < 10000 and new_number not in numbers[1]}) or numbers[0], numbers[1].add(number) or numbers[1]), initial=({0}, set())))[-1][1])))

if __name__ == "__main__":
	if len(sys.argv) > 1:
		filename = sys.argv[1]
	else:
		filename = os.path.dirname(sys.argv[0]) + "/input.txt"
	part1(filename)
	part2(filename)
