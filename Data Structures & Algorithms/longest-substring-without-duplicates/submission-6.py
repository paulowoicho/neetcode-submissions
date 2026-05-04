class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left_idx, right_idx = 0, 0
        longest = 0
        current = set()

        while right_idx < len(s):
            if s[right_idx] in current:
                current.remove(s[left_idx])
                left_idx += 1
            
            else:
                current.add(s[right_idx])
                right_idx += 1
            
            longest = max(right_idx - left_idx, longest)
            
        return longest

        