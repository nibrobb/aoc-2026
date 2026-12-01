#!/usr/bin/env python3

from collections import defaultdict

# Get frequency of each ID
out = defaultdict(int)
with open("input.txt") as file:
    for line in file:
        out[str(line.strip())] += 1

def product(x: list[int]) -> int:
    acc = 1
    for part in x:
        acc *= part
    return acc

out_sorted = sorted(out.items(), key=lambda x: x[1])

most_frequent = [int(a[0]) for a in out_sorted[-3:]]
solution_1 = product(most_frequent)
print(f"Three most frequent IDs: {most_frequent}")
print(f"Solution part one: {solution_1}")

least_frequent = [int(b[0]) for b in out_sorted[:3]]
solution_2 = product(least_frequent)
print(f"Three least frequent IDs: {least_frequent}")
print(f"Solution part two: {solution_2}")

