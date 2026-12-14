t = int(input())

for _ in range(t):
    n = int(input())

    x = n // 3
    r = n % 3

    if r == 0:
        h3 = x - 1
        h2 = x
        h1 = x + 1
    elif r == 1:
        h3 = x - 1
        h2 = x
        h1 = x + 2
    else:  # r == 2
        h3 = x - 1
        h2 = x + 1
        h1 = x + 2

    print(h2, h1, h3)