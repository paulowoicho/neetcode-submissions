class UnionFind:

    def __init__(self, n):
        self.parents = list(range(n))
    
    def find(self, x):
        if self.parents[x] == x:
            return x
        
        return self.find(self.parents[x])
    
    def union(self, x, y):
        x_rep = self.find(x)
        y_rep = self.find(y)

        if x_rep == y_rep:
            return
        
        self.parents[x_rep] = y_rep
    
    def count_components(self):
        parents = dict.fromkeys([self.find(i) for i in self.parents])
        return len(parents)

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        union_find = UnionFind(n)
        for edge in edges:
            union_find.union(edge[0], edge[1])
        
        return union_find.count_components()
        