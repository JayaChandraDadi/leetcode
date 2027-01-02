class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        res = ''
        l = 0
        r = 0
        n = len(s)
        hashmap = {}
        for key,value in knowledge:
            hashmap[key] = value
        while(r<n):
            if s[r]=='(':
                res+=s[l:r]
                temp = r + 1
                while(s[r]!=')'):
                    r+=1
                key = s[temp:r]
                if key not in hashmap:
                    res+='?'
                else:
                    res+=hashmap[key]
                r+=1
                l = r
            else:
                r+=1
        res+=s[l:r]
        return res