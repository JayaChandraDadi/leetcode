class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        st = []
        n = len(s)
        for i in range(n):
            if st and st[-1][0]==s[i]:
                st[-1][1]+=1
                if st[-1][1]==k:
                    st.pop()
            else:
                st.append([s[i],1])
        ans = ''
        for ch,ct in st:
            ans+=(ch*ct)
        return ans