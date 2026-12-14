class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        gains=[]
        for num in nums:
            s=str(num)
            s=sorted(s,reverse=True)
            largest= "".join(s)
            largest=int(largest)
            gain=largest-num
            gains.append(gain)
        gains.sort(reverse=True)
        sumi=0
        for i in range(k):
            sumi+=gains[i]
        total=sum(nums)
        return total+sumi
        
        