class UnionFind:
    def __init__(self,n):
        self.parent = [i for i in range(n+1)]
        self.rank = [0 for _ in range(n+1)]

    def find(self,x):
        while(x!=self.parent[x]):
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def union(self,x1,x2):
        p1 = self.find(x1)
        p2 = self.find(x2)
        if p1==p2:
            return False
        r1 = self.rank[p1]
        r2 = self.rank[p2]
        if r1>r2:
            self.parent[p2]=p1
            self.rank[p1]+=r2
        else:
            self.parent[p1]=p2
            self.rank[p2]+=r1
        return True
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        unionfind = UnionFind(n)
        for a,b in edges:
            result = unionfind.union(a,b)
            if not result:
                return [a,b]
        return []