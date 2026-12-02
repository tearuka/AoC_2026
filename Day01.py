#!/usr/bin/env python
# coding: utf-8

from collections import Counter

# read input
inp = open("inp/input_01.txt").read().splitlines()
inp = [int(num) for num in inp]

def multiply_frequent(input_list, part):
    count = Counter(input_list)
    frequent_items = [item for item, _ in count.most_common()]
    if part == 1:
        selected = frequent_items[:3]
    if part == 2:
        selected = frequent_items[-3:]
    total = 1
    for num in selected:
        total *= num
    return total


# part 1
print("Result for part 1: ", multiply_frequent(inp, 1))  # 369234600

# part 2
print("Result for part 2: ", multiply_frequent(inp, 2))  # 449414595