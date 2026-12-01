from itertools import combinations
inp = [[int(x) for x in y.strip().split(',')] for y in open('Input/2025/Day_9.txt', 'r').readlines()]
coord_pairs = combinations(inp, 2)

# Part 1
print(max([(abs(x[0] - y[0]) + 1) * (abs(x[1] - y[1]) + 1) for x, y in coord_pairs]))

# Part 2
x_vals = sorted(set([x[0] for x in inp]))
y_vals = sorted(set([x[1] for x in inp]))

x_map = {v: i for i, v in enumerate(x_vals)}
x_map_rev = {v: k for k, v in x_map.items()}

y_map = {v: i for i, v in enumerate(y_vals)}
y_map_rev = {v: k for k, v in y_map.items()}

inp_compressed = [(x_map[x[0]], y_map[x[1]]) for x in inp]
coord_pairs_compressed = combinations(inp_compressed, 2)

grid = {(x, y): '.' if (x, y) not in inp_compressed else '+' for y in range(len(y_vals)) for x in range(len(x_vals))}

# First get edges
for i in range(len(inp_compressed)):
    x1, y1 = inp_compressed[i]
    x2, y2 = inp_compressed[i + 1] if (i + 1) < len(inp_compressed) else inp_compressed[0]
   
    if x1 == x2:
        for y in range(min(y1, y2), max(y1, y2) + 1):
            grid[(x1, y)] = '+'
    elif y1 == y2:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            grid[(x, y1)] = '+'

# Then flood fill the insides
for y in range(len(y_vals)):
    for x in range(1, len(x_vals)):
        if grid[(x, y)] == '+':
            continue
        elif grid[(x, y)] == '.' and grid[(x - 1, y)] == '+':
            grid[(x, y)] = '-'
       
max_area = 0
# Now check all rectanges - if every space is inside, compute the area
for p1, p2 in coord_pairs_compressed:
    x1, y1 = p1
    x2, y2 = p2
   
    points_outside = any([grid[(x, y)] == '.' for y in range(min(y1, y2), max(y1, y2) + 1) for x in range(min(x1, x2), max(x1, x2) + 1)])
    if not points_outside:
        max_area = max( max_area, (abs(x_map_rev[x1] - x_map_rev[x2]) + 1) * (abs(y_map_rev[y1] - y_map_rev[y2]) + 1) )
print(max_area)
       
#       ..............
#       .......#XXX#..
#       .......X...X..
#       ..#XXXX#...X..
#       ..X........X..
#       ..#XXXXXX#.X..
#       .........X.X..
#       .........#X#..
#       ..............

for y in range(len(y_vals)):
    str = ''
    for x in range(len(x_vals)):
        str += grid[(x, y)]
    print(str)