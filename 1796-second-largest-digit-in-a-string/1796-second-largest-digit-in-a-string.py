class Solution:
    def secondHighest(self, s: str) -> int:
        maxi = float('-inf')
        max2 = float('-inf')
        n = len(s)
        for ch in s:
            if ch.isdigit():
                if int(ch)>maxi:
                    max2 = maxi
                    maxi = int(ch)
                elif int(ch)<maxi and int(ch)>max2:
                    max2 = int(ch)
        return max2 if max2!=float('-inf') else -1
