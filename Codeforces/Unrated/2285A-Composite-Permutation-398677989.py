t=int(input())
for _ in range(t):
    n=int(input())
    if n<4:
        print(-1)
        continue
    p=list(range(1,n+1))
    is_composite=False
    for i in range(2,n):
        if n%i==0:
            is_composite=True
            break
    if is_composite:
        p[0],p[-1]=p[-1],p[0]
    else:
        p[0],p[-2]=p[-2],p[0]
    print(*p)