class Solution:

    def encode(self, strs: List[str]) -> str:

        out = ""
        for string in strs:
            for char in string:
                # int value of a number can be more than one character
                out += str(ord(char)) + "-"
            out += "@"
        
        return out

    def decode(self, s: str) -> List[str]:

        current_digit = ""
        current_word = ""
        result = []
        for char in s:
            if char.isdigit():
                current_digit += char
            elif char == "-":
                current_word += chr(int(current_digit))
                current_digit = ""
            elif char == "@":
                result.append(current_word)
                current_word = ""
        
        return result
