import sys
import math
k = int(sys.stdin.readline())

def two_knights(n):
    for k in range(1, n + 1):
        all_possible =  k ** 2 * ( k ** 2 - 1) // 2
        attacking = 4 * (k - 1) * (k - 2)
        print(all_possible - attacking)

two_knights(k)

