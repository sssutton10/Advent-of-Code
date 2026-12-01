from collections import defaultdict
from heapq import heappop, heappush

inp = [x.strip() for x in open('C:/Users/suttos1/Documents/AOC/Input/2023/Day_16.txt', 'r').readlines()]

maze = {}
curr_dir = 1j
dirs = [1j, 1, -1j, -1]
for i, r in enumerate(inp):
    for j, c in enumerate(r):
        maze[complex(i, j)] = c
        if c == 'S':
            curr_pos = complex(i, j)
        if c == 'E':
            end_pos = complex(i, j)

score_totals = {(curr_pos, curr_dir):0}
min_dists = defaultdict(lambda: 1e9, {curr_pos:0})
next_steps = defaultdict(list, {1001:[(curr_pos-1, -1, 1)], 1:[(curr_pos+1j, 1j, 1)]})

while len(next_steps) > 0:
    score = min(next_steps)
    next_locs = next_steps.pop(score)
   
    for loc in next_locs:
        pos, cd, dist = loc
        if (pos, cd) in score_totals:
            continue
        score_totals[(pos, cd)] = score
        min_dists[pos] = min(min_dists[pos], dist)
       
        for d in dirs:
            if maze[pos+d] == '#' or (pos+d, d) in score_totals or (d + cd) == 0:
                continue
            if d == cd:
                next_steps[score+1].append((pos+d, d, dist+1))
            else:
                next_steps[score+1001].append((pos+d, d, dist+1))

# Part 1
score_min = min([score_totals[x] for x in score_totals if x[0] == end_pos])
print(score_min)

# Part 2 - 