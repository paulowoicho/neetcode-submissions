class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        stack = []
        for char in s:
            if char in bracket_map:
                close_bracket = bracket_map[char]
                if stack and stack[-1] == close_bracket:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return not stack
