t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    for i in range(0, n, 2):
        if a[i] % 2 != a[0] % 2:
            print("No")
            break
    else:
        for i in range(1, n, 2):
            if a[i] % 2 != a[1] % 2:
                print("NO")
                break
        else:
            print("YES")