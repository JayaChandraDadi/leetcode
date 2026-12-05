class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        r = 0
        n = len(nums)
        sum1 = 0
        minlength = float('inf')
        while(r<n):
            sum1+=nums[r]
            while(sum1>=target):
                minlength = min(minlength,r-l+1)
                sum1-=nums[l]
                l+=1
            r+=1
        return minlength if minlength!=float('inf') else 0