#!/usr/bin/env python3
n, list_el = int(input()), [x for x in input().split()]

def permutation(X):
    recursion_list = []
    for item in X:
        remaing_elem = [i for i in X if i != item]
        if len(remaing_elem) != 0:
            for perm in permutation(remaing_elem):
                recursion_list.append(item + perm)
        else:
            return item
    return recursion_list

def factorial(num):
    if num - 1 != 0:
        return factorial(num - 1) * num
    else:
        return 1


result = permutation(list_el)

for i in range(factorial(n)):
    print(*result[i])
print()