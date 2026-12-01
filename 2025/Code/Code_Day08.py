inp = [tuple(int(x) for x in y.strip().split(',')) for y in open('Input/2025/Day_8.txt', 'r').readlines()]

class coord_pair:
    def __init__(self, c1, c2):
        self.c1 = c1
        self.c2 = c2
        self.distance = ((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2 + (c1[2] - c2[2]) ** 2) ** 0.5

# Parts 1 and 2
dists = []
for i in range(len(inp)):
    for j in range(i+1, len(inp)):
        dists.append(coord_pair(inp[i], inp[j]))
       
dists.sort(key=lambda x: x.distance)

circuits = {}
circuit_map = {}
key_val = 0
i = -1
num_connections = 1000
while True:
    i += 1
    cpair = dists[i]

    if cpair.c1 in circuit_map and cpair.c2 in circuit_map:
        if circuit_map[cpair.c1] == circuit_map[cpair.c2]:
            continue
        else:
            circuits[key_val] = circuits[circuit_map[cpair.c1]].union(circuits[circuit_map[cpair.c2]]).union({cpair.c1, cpair.c2})
            del circuits[circuit_map[cpair.c1]]
            del circuits[circuit_map[cpair.c2]]
            for k in circuits[key_val]:
                circuit_map[k] = key_val
            key_val += 1
           
    elif cpair.c1 in circuit_map:
        circuits[circuit_map[cpair.c1]].add(cpair.c2)
        circuit_map[cpair.c2] = circuit_map[cpair.c1]
    elif cpair.c2 in circuit_map:
        circuits[circuit_map[cpair.c2]].add(cpair.c1)
        circuit_map[cpair.c1] = circuit_map[cpair.c2]
    else:
        circuits[key_val] = set([cpair.c1, cpair.c2])
        circuit_map[cpair.c1] = key_val
        circuit_map[cpair.c2] = key_val
        key_val += 1
       
    if i == num_connections:
        longest_circuits = sorted([len(x) for x in circuits.values() if x])
        print(longest_circuits[-1] * longest_circuits[-2] * longest_circuits[-3])
   
    if len(circuits[circuit_map[cpair.c1]]) == len(inp) or len(circuits[circuit_map[cpair.c2]]) == len(inp):
        print(cpair.c1[0] * cpair.c2[0])
        break