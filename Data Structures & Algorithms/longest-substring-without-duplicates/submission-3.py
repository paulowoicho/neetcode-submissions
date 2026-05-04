class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}
        longest_substring = 0
        left_pointer = 0

        for right_pointer, char in enumerate(s):
            if char in char_index and char_index[char] >= left_pointer:
                left_pointer = char_index[char] + 1
            else:
                longest_substring = max(longest_substring, right_pointer - left_pointer + 1)
            
            char_index[char] = right_pointer

        return longest_substring
