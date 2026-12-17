class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n<=2:
            return n
        prefix = [1]*n
        prefix[1] = 2
        for i in range(2,n):
            if nums[i] - nums[i-1]==nums[i-1] - nums[i-2]:
                prefix[i] = prefix[i-1] + 1
            else:
                prefix[i] = 2
        suffix = [1]*n
        suffix[n-1] = 1
        suffix[n-2] = 2
        for i in range(n-3,-1,-1):
            if nums[i+2] - nums[i+1]==nums[i+1] - nums[i]:
                suffix[i] = suffix[i+1] + 1
            else:
                suffix[i] = 2
        ans = max(prefix[n-2]+1,suffix[1]+1)
        for i in range(1,n-1):
            ans = max(ans,prefix[i-1]+1,suffix[i+1]+1)
            d = (nums[i+1] - nums[i-1])//2
            if (nums[i+1] - nums[i-1])%2==1:
                continue
            left = 1
            right = 1
            if i>=2 and (nums[i-1] - nums[i-2])==d:
                left = prefix[i-1]
            if i<n-2 and (nums[i+2] - nums[i+1])==d:
                right = suffix[i+1]
            ans = max(ans,left+right+1)
        return ans