t = int(input())

for _ in range(t):
    n = int(input())

    ans = 10**9

    for _ in range(n):
        d, s = map(int, input().split())
        ans = min(ans, d + (s - 1) // 2)

    print(ans)