class Solution:
    def canAliceWin(self, n: int) -> bool:
        i = 10
        while(n>=i):
            n-=i
            i-=1
        if i%2==0:
            return False
        return True