from collections import Counter

day_inp = [int(x) for x in open('./2026/Inputs/Day1.txt')]
ids = Counter(day_inp)
p1 = [x[0] for x in ids.most_common(3)]
print(p1[0] * p1[1] * p1[2])

p2 = [x[0] for x in ids.most_common()][-3:]
print(p2[0] * p2[1] * p2[2])