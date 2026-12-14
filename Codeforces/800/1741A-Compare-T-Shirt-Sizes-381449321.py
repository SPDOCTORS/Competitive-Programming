t=int(input())
for _ in range(t):
    a,b=input().split()
    if a==b:
        print("=")
    elif a[-1]!=b[-1]:
        if a[-1]=="S":
            print("<")
        elif a[-1]=="M":
            if b[-1]=="S":
                print(">")
            else:
                print("<")
        else:
            print(">")
    else:
        if a[-1]=="S":
            if len(a)>len(b):
                print("<")
            else:
                print(">")
        elif a[-1]=="M":
            print("=")
        else:
            if len(a)>len(b):
                print(">")
            else:
                print("<")