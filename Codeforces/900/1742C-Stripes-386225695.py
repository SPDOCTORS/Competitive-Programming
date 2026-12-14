t=int(input())
for _ in range(t):
    input()
    grid=[input() for i in range(8)]
    r="RRRRRRRR"
    found=False
    for row in grid:
        if row==r:
            found=True
    if found:
        print("R")
    else:
        print("B")