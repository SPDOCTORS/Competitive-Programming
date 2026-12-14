class Solution:
    def countValidSubstrings(self, s: str) -> int:
        count=0
        left=0
        for right in range (len(s)):
            if right>=2 and  s[right-2:right+1]=="abc":
                left=right-1
            count+=right-left+1
        return count
        