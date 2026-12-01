class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)
        hashmap = {}
        ans = []
        for word in strs:
            wordmap = [0]*26
            for ch in word:
                wordmap[ord(ch) - ord('a')]+=1
            wordmap = tuple(wordmap)
            if wordmap not in hashmap:
                hashmap[wordmap] = []
            hashmap[wordmap].append(word)
        for wordmap,wordarr in hashmap.items():
            ans.append(wordarr)
        return ans