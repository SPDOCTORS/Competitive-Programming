n = int(input())
a = list(map(int, input().split()))

ans = []

for i in range(n):
    if a[i] not in a[i + 1:]:
        ans.append(a[i])

print(len(ans))
print(*ans)