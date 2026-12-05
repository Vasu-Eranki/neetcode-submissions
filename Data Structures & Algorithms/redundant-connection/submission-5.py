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
        parent_of_x1 = self.find(x1)
        parent_of_x2 = self.find(x2)
        if parent_of_x1==parent_of_x2:
            return False 
        rank_of_x1 = self.rank[parent_of_x1]
        rank_of_x2 = self.rank[parent_of_x2]
        if rank_of_x1>rank_of_x2:
            self.parent[parent_of_x2]=parent_of_x1
            self.rank[parent_of_x2]+=rank_of_x1
        elif rank_of_x1<rank_of_x2:
            self.parent[parent_of_x1]=parent_of_x2
            self.rank[parent_of_x1]+=rank_of_x2
        else:
            self.parent[parent_of_x1]=parent_of_x2
            self.rank[parent_of_x1]+=rank_of_x2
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