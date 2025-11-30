#!/usr/bin/env python3

def combinations(X, k, current_comb = [], start_index = 0):
    if len(current_comb) == k:
        print(" ".join(current_comb))
        return

    for i in range(start_index, len(X)):
        current_comb.append(X[i])
        combinations(X, k, current_comb, i + 1)
        current_comb.pop()

n, k, = [int(x) for x in input().split()]
X = [x for x in input().split()]

combinations(X, k)
print()