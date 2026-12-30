class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        hashmap1 = {}
        hashmap2 = {}
        l = 0
        s1+=' '
        s2+=' '
        n1 = len(s1)
        n2 = len(s2)
        for r in range(n1):
            if s1[r]==' ':
                word = s1[l:r]
                if word not in hashmap1:
                    hashmap1[word] = 0
                hashmap1[word]+=1
                l = r+1
        l = 0
        for r in range(n2):
            if s2[r]==' ':
                word = s2[l:r]
                if word not in hashmap2:
                    hashmap2[word] = 0
                hashmap2[word]+=1
                l = r+1
        ans = []
        for el,freq in hashmap1.items():
            if (el not in hashmap2) and freq==1:
                ans.append(el)
        for el,freq in hashmap2.items():
            if (el not in hashmap1) and freq==1:
                ans.append(el)
        return ans
            