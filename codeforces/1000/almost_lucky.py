n = int(input())

lucky_numbers = [4, 7, 44, 47, 74, 77, 444, 447, 474, 477, 744, 747, 774, 777]

if any(n % x == 0 for x in lucky_numbers):
    print("YES")
else:
    print("NO")