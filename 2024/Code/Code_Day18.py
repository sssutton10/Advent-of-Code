from collections import defaultdict, deque

mem_space = defaultdict(str)
inp = [[int(y) for y in x.strip().split(',')] for x in open('C:/Users/sssut/Documents/Python Scripts/Advent of Code/2024/Inputs/Input_Day18.txt', 'r').readlines()]

# Part 1
def bfs(num_bytes, grid_end):
    ret_val = None

    for i in range(grid_end+1):
        for j in range(grid_end+1):
            if [j, i] in inp[:num_bytes]:
                mem_space[complex(i, j)] = '#'
            else:
                mem_space[complex(i, j)] = '.'

    dirs = [-1, 1, -1j, 1j]
    next_steps = deque([(d, 1) for d in dirs if mem_space[d] not in ['', '#']])
    seen = set([complex(0, 0)])

    while len(next_steps) > 0:
        pos, dist = next_steps.popleft()
        if pos in seen:
            continue
        if pos == complex(grid_end, grid_end):
            ret_val = dist
            break
        seen.add(pos)
        
        for d in dirs:
            if (pos + d) in seen or mem_space[pos+d] in ['#', '']:
                continue
            next_steps.append((pos+d, dist+1))
    return ret_val

bfs(1024, 70)

# Part 2
start = 1024
end = len(inp)

while True:
    if (end - start) < 2:
        break
    check_ind = int((start + end) / 2)
    if bfs(check_ind, 70):
        start = check_ind
    else:
        end = check_ind
bfs(start, 70)
bfs(end, 70)

inp[start]
