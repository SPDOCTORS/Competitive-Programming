class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n=len(nums)
        count=0
        for i in range(n):
            freq={}
            expected_freq={}
            bad=0
            for j in range(i,n):
                num=nums[j]
                if num not in freq:
                    expected=len(freq)+1
                    expected_freq[num]=expected
                    freq[num]=1
                    if freq[num]!=expected:
                        bad+=1
                else:
                    old_freq=freq[num]
                    new_freq=old_freq+1
                    expected=expected_freq[num]
                    if old_freq!=expected and new_freq==expected:
                        bad-=1
                    if old_freq==expected and new_freq!=expected:
                        bad+=1
                    freq[num]=new_freq
                if bad==0:
                    count+=1
        return count
                
        