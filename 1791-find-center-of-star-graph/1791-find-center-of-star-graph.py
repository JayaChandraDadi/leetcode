class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)
        for i in range(1,n):
            if edges[i-1][0]==edges[i][0]:
                return edges[i][0]
            elif edges[i-1][0]==edges[i][1]:
                return edges[i][1]
            elif edges[i-1][1]==edges[i][1]:
                return edges[i][1]
            elif edges[i-1][1]==edges[i][0]:
                return edges[i][0]
            else:
                continue
        