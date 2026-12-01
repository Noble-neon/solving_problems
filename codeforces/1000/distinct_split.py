import sys

t = sys.stdin.readline()
if t:
    t = int(t.strip())
    for _ in range(t):
        n = int(sys.stdin.readline().strip())
        s = sys.stdin.readline().strip()

        suf = [0] * n
        seen = set()
        for i in range(n - 1, -1, -1):
            seen.add(s[i])
            suf[i] = len(seen)

        prefix_seen = set()
        ans = 0

        for j in range(n - 1):
            prefix_seen.add(s[j])
            total = len(prefix_seen) + suf[j + 1]
            if total > ans:
                ans = total

        print(ans)