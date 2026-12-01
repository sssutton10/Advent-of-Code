from collections import defaultdict, Counter

inp = open("C:/Users/suttos1/Documents/Misc/AOC/Input/2018/Day_12.txt").readlines()
plants = list(inp[0].strip().replace('initial state: ', ''))

plants = ['.'] * 300 + plants + ['.'] * 300
outcomes = defaultdict(lambda: '.', {x: y for x, y in [line.strip().split(' => ') for line in inp[2:]]})

# Part 1
for i in range(20):
    new_plants = plants.copy()
    for j in range(2, len(plants) - 2):
        check_str = ''.join(plants[j-2:j+3])
        new_plants[j] = outcomes[check_str]
    plants = new_plants

print(sum([i - 100 for i, x in enumerate(plants) if x == '#']))
       

# Part 2
for i in range(300):
    new_plants = plants.copy()
    for j in range(2, len(plants) - 2):
        check_str = ''.join(plants[j-2:j+3])
        new_plants[j] = outcomes[check_str]
    plants = new_plants
    first_plant = plants.index('#')
    print(first_plant)
