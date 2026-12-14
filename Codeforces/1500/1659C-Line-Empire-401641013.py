import sys

def main():
    data = sys.stdin.buffer.read().split()
    p = 0
    t = int(data[p]); p += 1
    out = []
    for _ in range(t):
        n = int(data[p]); a = int(data[p+1]); b = int(data[p+2]); p += 3
        x = list(map(int, data[p:p+n])); p += n
        total = sum(x)
        # k = 0: capital never moves, every kingdom conquered from position 0
        best = b * total
        pref = 0
        for k in range(1, n):
            pref += x[k-1]                      # x_1 + ... + x_k (1-based)
            xk = x[k-1]
            # cities 1..k+1 conquered from x_0..x_k, the rest from x_k
            cost = b * total - b * (pref + (n - k - 1) * xk) + a * xk
            if cost < best:
                best = cost
        out.append(str(best))
    sys.stdout.write("\n".join(out) + "\n")

main()