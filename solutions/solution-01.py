#!/usr/bin/env python3
n, m = [int(i) for i in input().split()]
X = {x for x in input().split()}
R = [tuple(input().split()) for _ in range(m)]

R_flag = 'R' if all((i, i) in R for i in X) else '*'
S_flag = 'S' if all((pair[1], pair[0]) in R for pair in R) else '*'
T_flag = 'T' if all(((pair1[0], pair2[1]) in R) for pair1 in R for pair2 in R if pair1[1] == pair2[0]) else '*'
A_flag = 'A' if all(i[1] == i[0] for i in R if (i[1], i[0]) in R) else '*'

print(R_flag + S_flag + T_flag + A_flag)