class Solution:
    def dailyTemperatures(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [0]*n
        st = []
        for i in range(n):
            while st and nums[st[-1]]<nums[i]:
                idx = st.pop()
                ans[idx] = i - idx
            st.append(i)
        return ans