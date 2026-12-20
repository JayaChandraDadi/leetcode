class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            min1 = float('inf')
            max1 = float('-inf')
            for j in range(i,n):
                min1 = min(min1,nums[j])
                max1 = max(max1,nums[j])
                ans+=(max1-min1)
        return ans