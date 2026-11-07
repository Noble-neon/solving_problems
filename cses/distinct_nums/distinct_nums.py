import sys


def main():
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    nums = sorted(int(x) for x in tokens[1:])

    if not nums:
        sys.stdout.write("0")
        return

    unique_count = 1 + sum(1 for i in range(1, len(nums)) if nums[i] != nums[i - 1])

    sys.stdout.write(str(unique_count))


if __name__ == '__main__':
    main()