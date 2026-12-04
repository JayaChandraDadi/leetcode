class Solution:
    def evalRPN(self, nums: list[str]) -> int:
        n = len(nums)
        st = []
        for i in range(n):
            if nums[i]=='+' or nums[i]=='-' or nums[i]=='*' or nums[i]=='/':
                el2 = st.pop()
                el1 = st.pop()
                if nums[i]=='+':
                    st.append(el1 + el2)
                elif nums[i]=='-':
                    st.append(el1-el2)
                elif nums[i]=='*':
                    st.append(el1*el2)
                else:
                    st.append(int(el1/el2))
            else:
                st.append(int(nums[i]))
        return st[-1]