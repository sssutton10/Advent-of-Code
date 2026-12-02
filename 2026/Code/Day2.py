from collections import Counter

waypoints = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
day_inp = [waypoints[x] for x in list(open('./2026/Inputs/Day2.txt').read().strip())]

pos, p1 = 1, 0
for x in day_inp:
    if x == pos:
        p1 += 6
    else:
        p1 += (x - pos) % 6
        pos = x
print(p1)

# Part 2
wp_counts = Counter(day_inp)

pos, p2 = 1, 0

while wp_counts.total() > 0:
    if wp_counts[pos] > 0:
        p2 += 6 * wp_counts[pos]
        wp_counts[pos] = 0
    else:
        next_highest = (pos - 1) if pos > 1 else 6
        while True:
            if wp_counts[next_highest] > 0:
                break
            next_highest = next_highest - 1 if next_highest > 1 else 6
        p2 += (next_highest - pos) % 6
        pos = next_highest
        wp_counts[pos] -= 1
print(p2)
