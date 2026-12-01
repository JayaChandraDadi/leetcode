class Solution:
    def minWindow(self, s: str, t: str) -> str:
        hashmap = {}
        for i in range(len(t)):
            if t[i] not in hashmap:
                hashmap[t[i]] = 0
            hashmap[t[i]]+=1
        length = len(t)
        l = 0
        r = 0
        minlength = float('inf')
        ans = ''
        while(r<len(s)):
            if s[r] in hashmap:
                if hashmap[s[r]]>0:
                    length-=1
                hashmap[s[r]]-=1
            while(length==0):
                if r-l+1<minlength:
                    minlength = r-l+1
                    ans = s[l:r+1]
                if s[l] in hashmap:
                    hashmap[s[l]]+=1
                    if hashmap[s[l]]>0:
                        length+=1
                l+=1
            r+=1
        return ans