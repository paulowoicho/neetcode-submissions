class Solution:
    def isValid(self, s: str) -> bool:

        paren_map = {
            '}' : '{',
            ')' : '(',
            ']' : '['
        }

        stack = []
        for paren in s:
            if paren not in paren_map:
                stack.append(paren)
            else:
                if stack and stack[-1] == paren_map[paren]:
                    stack = stack[:-1]
                else:
                    return False
        
        return True if not stack else False
        
        