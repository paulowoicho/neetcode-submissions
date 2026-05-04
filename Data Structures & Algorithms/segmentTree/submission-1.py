class SegmentTreeNode:
    def __init__(self, total, L, R):
        self.sum = total
        self.left = None
        self.right = None
        self.L = L
        self.R = R
        
    # O(n)
    @staticmethod
    def build(nums, L, R):
        if L == R:
            return SegmentTreeNode(nums[L], L, R)

        M = (L + R) // 2
        root = SegmentTreeNode(0, L, R)
        root.left = SegmentTreeNode.build(nums, L, M)
        root.right = SegmentTreeNode.build(nums, M + 1, R)
        root.sum = root.left.sum + root.right.sum
        return root

    # O(logn)
    def update(self, index, val):
        if self.L == self.R:
            self.sum = val
            return
        
        M = (self.L + self.R) // 2
        if index > M:
            self.right.update(index, val)
        else:
            self.left.update(index, val)
        self.sum = self.left.sum + self.right.sum
        
    # O(logn)
    def rangeQuery(self, L, R):
        if L == self.L and R == self.R:
            return self.sum
        
        M = (self.L + self.R) // 2
        if L > M:
            return self.right.rangeQuery(L, R)
        elif R <= M:
            return self.left.rangeQuery(L, R)
        else:
            return (self.left.rangeQuery(L, M) +
                    self.right.rangeQuery(M + 1, R))


class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.st = SegmentTreeNode.build(nums, 0, len(nums) - 1)
    
    def update(self, index: int, val: int) -> None:
        self.st.update(index, val)
            
    def query(self, L: int, R: int) -> int:
        return self.st.rangeQuery(L, R)

