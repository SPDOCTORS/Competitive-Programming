t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    cnt=[0]*26
    for ch in s:
        cnt[ord(ch)-ord('A')]+=1
    ans=0
    for i in range(26):
        if cnt[i]>=i+1:
            ans+=1
    print(ans)