import sys

data = sys.stdin.buffer.read().split()
if data:
    t = int(data[0])
    idx = 1

    for _ in range(t):
        n = int(data[idx])
        k = int(data[idx + 1])
        s = data[idx + 2]
        idx += 3

        b_count = 0
        for i in range(k):
            if s[i] == ord("B"):
                b_count += 1

        max_b = b_count
        for i in range(k, n):
            if s[i] == ord("B"):
                b_count += 1
            if s[i - k] == ord("B"):
                b_count -= 1
            if b_count > max_b:
                max_b = b_count

        recolors = k - max_b
        sys.stdout.write(f"{recolors if recolors > 0 else 0}\n")