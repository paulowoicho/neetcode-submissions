class MinStack:

    def __init__(self):
        self.stack = []
        self.min_vals = []    

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min_vals:
            min_val = min(self.min_vals[-1], val)
        else:
            min_val = val
        self.min_vals.append(min_val) 

    def pop(self) -> None:
        self.stack.pop()
        self.min_vals.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        if self.min_vals:
            return self.min_vals[-1]
        
