class Solution:
    def find(self,x,parent):
        if parent[x]!=x:
            parent[x] = self.find(parent[x],parent)
        return parent[x]
    def union(self,u,v,parent,size):
        pu = self.find(u,parent)
        pv = self.find(v,parent)
        if pu==pv:
            return False
        if size[pu]>=size[pv]:
            parent[pv] = pu
            size[pv]+=size[pu]
        else:
            parent[pu] = pv
            size[pu]+=size[pv]
        return True
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = [i for i in range(n+1)]
        size = [1]*(n+1)
        for u,v in edges:
            if self.union(u,v,parent,size)==False:
                return [u,v]