import sys

n = int(sys.stdin.readline())
total = n * (n + 1) // 2

if total % 2:
    sys.stdout.write("NO\n")
else:
    target = total // 2
    first = []
    second = []

    for number in range(n, 0, -1):
        if number <= target:
            first.append(str(number))
            target -= number
        else:
            second.append(str(number))

    sys.stdout.write(
        f"YES\n{len(first)}\n"
        + " ".join(first)
        + f"\n{len(second)}\n"
        + " ".join(second)  
        + "\n"
    )
"""import sys
data = list(map(int, sys.stdin.buffer.read().split()))
r = str(len(set(data[1:])))
sys.stdout.write(r)"""
