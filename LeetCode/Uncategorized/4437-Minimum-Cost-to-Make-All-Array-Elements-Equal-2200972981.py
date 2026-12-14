class Solution:
    def minCost(self, nums: list[int]) -> int:
        n=len(nums)
        mini=float('inf')
        count=1
        for i in range(1,n):
            if nums[i]==nums[i-1]:
                count+=1
            else:
                start=i-count
                end=i-1
                if start<n-1 and end>=1:
                    cost=(n-count)*nums[i-1]
                    mini=min(mini,cost)
                count=1
        start=n-count
        end=n-1
        if start<n-1 and end>=1:
            cost=(n-count)*nums[n-1]
            mini=min(mini,cost)
        return mini
                
        