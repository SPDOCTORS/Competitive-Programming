t=int(input())
for _ in range(t):
    n,q=map(int,input().split())
    a=list(map(int,input().split()))
    prefix=[0]*n
    prefix[0]=a[0]
    for i in range(1,n):
        prefix[i]=prefix[i-1]+a[i]
    total=prefix[-1]
    for _ in range(q):
        l,r,k=map(int,input().split())
        if l==1:
            old=prefix[r-1]
        else:
            old=prefix[r-1] - prefix[l-2]
        new=total-old+(r-l+1)*k
        if new%2==1:
            print("YES")
        else:
            print("NO")