import operator
ops = { "+": operator.add, "-": operator.sub, '*' : operator.mul, '/' : operator.truediv}


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in range(len(tokens)):
            if tokens[i] in ops:
                right_operand = stack.pop()
                left_operand = stack.pop()
                res = ops[tokens[i]](left_operand, right_operand)
                if tokens[i] == '/':
                    res = int(res)
                stack.append(res)
            else:
                stack.append(int(tokens[i]))
        
        res = stack.pop()
        return res

