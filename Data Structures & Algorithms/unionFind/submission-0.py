class UnionFind:
    
    def __init__(self, n: int):
        
        # Initialize the parent array with each 
        # element as its own representative
        self.parent = list(range(n))
        # if n == 5, then self.parent is [0, 1, 2, 3, 4]
        # Each element is a reference to the parent.

    def find(self, x: int) -> int:
        
        # If x itself is root or representative.
        # i.e. self.parent[2] == 2
        if self.parent[x] == x:
            return x
        
        return self.find(self.parent[x])

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


    def union(self, x: int, y: int) -> bool:
        # Representative of set containing x
        x_rep = self.find(x)
        
        # Representative of set containing y
        y_rep = self.find(y)

        if x_rep == y_rep:
            return False
        
        # Make the representative of x's set
        # be the representative of y's set
        self.parent[x_rep] = y_rep
        
        return True

    def getNumComponents(self) -> int:
        parents = set()
        for i in range(len(self.parent)):
            parents.add(self.find(i))
        
        return len(parents)

