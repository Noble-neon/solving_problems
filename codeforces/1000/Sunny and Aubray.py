t = int(input())

for q in range(t):
    n = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))

    difference = 0
    swapped = False

    for i in range(n):
        if not swapped:
            if difference + x[i] - y[i] >= 0:
                difference += x[i] - y[i]
            else:
                swapped = True
        else:
            if difference - (x[i] - y[i]) >= 0:
                difference -= x[i] - y[i]
            else:
                swapped = False

    if difference > 0:
        print("Sunny")
    elif difference < 0:
        print("Aubrey")
