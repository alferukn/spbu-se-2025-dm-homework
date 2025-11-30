#!/usr/bin/env python3
n, m = [int(i) for i in input().split()]
X = {x for x in input().split()}
E = {x : [] for x in X}
edge_count_before_elem = {x : 0 for x in sorted(X)}

for _ in range(m):
    x, y = input().split()
    E[x].append(y)
    edge_count_before_elem[y] += 1

result = []

while len(result) < n:
    edge_count_0_before_elem = [x for x in X if edge_count_before_elem[x] == 0 and x not in result]

    current = edge_count_0_before_elem[0]
    result.append(current)

    for neighbor in E[current]:
        edge_count_before_elem[neighbor] -= 1

for i in range(n):
    print(result[i], i + 1)