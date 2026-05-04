from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left, right = 0, 0
        window = defaultdict(int)
        max_freq = 0
        max_len = 0

        while right < len(s):
            window[s[right]] += 1
            max_freq = max(max_freq, window[s[right]])
            window_size = (right - left) + 1
            if window_size - max_freq > k:
                window[s[left]] -= 1
                left += 1

            max_len = max((right - left) + 1, max_len)
            right += 1
            
        return max_len