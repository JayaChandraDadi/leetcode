class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [1]*n
        suffix = [1]*n
        ans = 0
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                prefix[i] = prefix[i-1] + 1
        for i in range(n-2,-1,-1):
            if nums[i+1]>=nums[i]:
                suffix[i] = suffix[i+1] +1
        for i in range(n):
            left = prefix[i-1] if i>0 else 0
            right = suffix[i+1] if i<n-1 else 0
            ans = max(ans,left+1,right+1)
            if 0< i < n-1 and nums[i-1]<=nums[i+1]:
                ans = max(ans,left + right + 1)
        return ans
         