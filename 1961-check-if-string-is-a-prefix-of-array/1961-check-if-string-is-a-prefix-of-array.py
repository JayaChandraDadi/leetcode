class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        length = len(s)
        i = 0
        j = 0
        while(i<length and j<len(words)):
            word = words[j]
            n = len(word)
            if s[i:i+n]!=word:
                return False
            i+=n
            j+=1
        if i<length:
            return False
        return True
            