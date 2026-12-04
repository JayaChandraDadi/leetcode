class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        nums = []
        for i in range(n):
            time = (target - position[i])/speed[i]
            nums.append([position[i],time])
        nums.sort(key=lambda x:x[0],reverse=True)
        maxtime = float('-inf')
        fleet = 0
        for pos,time in nums:
            if maxtime<time:
                maxtime = time
                fleet+=1
        return fleet