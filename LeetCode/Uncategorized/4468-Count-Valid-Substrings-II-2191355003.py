class Solution:
    def countValidSubstrings(self, s: str) -> int:
        last_a=-1
        last_ab=-1
        n=len(s)
        count=0
        left=0
        for right in range(n):
            if s[right]=="a":
                last_a=right
            elif s[right]=="b":
                if last_a!=-1:
                    last_ab=last_a
            elif s[right]=="c":
                if last_ab!=-1:
                    left=max(left,last_ab+1)
            count+=right-left+1
        return count
                    