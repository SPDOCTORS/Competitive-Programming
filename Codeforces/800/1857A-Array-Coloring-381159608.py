t=int(input())
for _ in range(t):
    s=input()
    arr=list(map(int, input().split()))
    if sum(arr)%2==0:
        print("YES")
    else:
        print("NO")