class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        map1 = {}
        map2 = {}
        ans = 0
        for word in words1:
            if word not in map1:
                map1[word] = 0
            map1[word]+=1
        for word in words2:
            if word not in map2:
                map2[word] = 0
            map2[word]+=1
        for word,freq in map1.items():
            if word in map2:
                if freq==1 and map2[word]==1:
                    ans+=1
        return ans