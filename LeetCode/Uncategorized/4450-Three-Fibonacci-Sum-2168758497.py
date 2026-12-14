class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        a=0
        b=1
        c=1
        while a+b+c<=n:
            if n==a+b+c:
                return True
            d=b+c
            a,b,c=b,c,d
        return False
        
        