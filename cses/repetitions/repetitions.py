import sys

def solve():
    dna = sys.stdin.read().strip()

    if not dna:
        print(0)
        return

    max_len = 1
    current_len = 1

    for i in range(1, len(dna)):
        if dna[i] == dna[i - 1]:
            current_len += 1
        else:
            if current_len > max_len:
                max_len = current_len
            current_len = 1

    if current_len > max_len:
        max_len = current_len

    print(max_len)

if __name__ == '__main__':
    solve()