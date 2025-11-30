#!/usr/bin/env python3
n, m = [int(i) for i in input().split()]
X = {x for x in input().split()}
E = {}

for _ in range(m):
    x, y = input().split()
    if x not in E:
        E[x] = []
    E[x].append(y)

def has_way(start, end):
    if start == end:
        return True
    if start not in E:
        return False

    for nieghbor in E[start]:
        if has_way(nieghbor, end):
            return True
    return False

min_elements = []
max_elements = []

for elem in X:
    is_min = True
    is_max = True

    for el_other in X:
        if el_other != elem:
            if has_way(el_other, elem):
                is_min = False
            if has_way(elem, el_other):
                is_max = False

    if is_min:
        min_elements.append(elem)
    if is_max:
        max_elements.append(elem)

least_element = None
greatest_element = None

if len(min_elements) == 1:
    least_element = min_elements[0]

if len(max_elements) == 1:
    greatest_element = max_elements[0]

print(" ".join(sorted(min_elements)))
print(" ".join(sorted(max_elements)))
print(least_element if least_element else "-")
print(greatest_element if greatest_element else "-")