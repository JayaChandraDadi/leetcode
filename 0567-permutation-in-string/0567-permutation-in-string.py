class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        s1_map = [0]*26
        s2_map = [0]*26
        ct = 0
        for i in range(len(s1)):
            s1_map[ord(s1[i]) - ord('a')]+=1
            s2_map[ord(s2[i]) - ord('a')]+=1
        if s1_map==s2_map:
            return True
        for i in range(26):
            if s1_map[i]==s2_map[i]:
                ct+=1
        l = 0
        r = len(s1)
        while(r<len(s2)):
            if ct==26:
                return True
            idx = ord(s2[r]) - ord('a')
            s2_map[idx]+=1
            if s1_map[idx]==s2_map[idx]:
                ct+=1
            elif s1_map[idx] + 1 == s2_map[idx]:
                ct-=1
            idx = ord(s2[l]) - ord('a')
            s2_map[idx]-=1
            if s1_map[idx]==s2_map[idx]:
                ct+=1
            elif s1_map[idx] - 1 == s2_map[idx]:
                ct-=1
            l+=1
            r+=1
        return ct==26

