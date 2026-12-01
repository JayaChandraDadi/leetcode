from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        st = deque()
        ans = []
        for i in range(k):
            while st and nums[st[-1]]<=nums[i]:
                st.pop()
            st.append(i)
        l = 0
        r = k
        ans.append(nums[st[0]])
        while(r<len(nums)):
            while st and st[0]<=l:
                st.popleft()
            while st and nums[st[-1]]<=nums[r]:
                st.pop()
            st.append(r)
            ans.append(nums[st[0]])
            r+=1
            l+=1
        return ans