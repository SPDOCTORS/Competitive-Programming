t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    sorting=sorted(a)
    found=True
    for i in range(n):
        if a[i]%2!=sorting[i]%2:
            found=False
            break
    if found:
        print("YES")
    else:
        print("NO")