class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n=len(nums)
        count=0
        if n==1:
            return 1
        if nums[0]>=nums[1]:
            count+=1
        if nums[n-1]>=nums[n-2]:
            count+=1
        for i in range(1,n-1):
            if 2*nums[i]>=nums[i-1]+nums[i+1]:
                count+=1
        return count
            
        