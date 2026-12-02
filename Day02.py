
#!/usr/bin/env python
# coding: utf-8

from collections import Counter

# read input
inp = open("inp/input_02.txt").read().strip()

order = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
order_far = ['r', 'v', 'b', 'g', 'y', 'o']

colors = {
    'r': [6,1,2,3,4,5],
    'o': [5,6,1,2,3,4],
    'y': [4,5,6,1,2,3],
    'g': [3,4,5,6,1,2],
    'b': [2,3,4,5,6,1],
    'v': [1,2,3,4,5,6]
}

def total_distance(program, part):
    if part == 2:
        count = Counter(program)
        program = [item for item in order_far for _ in range(count[item])]
    total = 0
    current_letter = 'r'
    for next_letter in program:
        total += colors[current_letter][order[next_letter]]
        current_letter = next_letter
    return total


# part 1
print("Result for part 1: ", total_distance(inp, 1))  # 3492

# part 2
print("Result for part 2: ", total_distance(inp, 2))  # 5749