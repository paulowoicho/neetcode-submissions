class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        max_length = 0
        max_count = 0
        left = 0

        for right in range(len(s)):
            # Expand the window
            count[s[right]] = count.get(s[right], 0) + 1
            max_count = max(max_count, count[s[right]])

            # If the window is invalid, shrink it
            while (right - left + 1) - max_count > k:
                count[s[left]] -= 1
                left += 1

            # Update the max length
            max_length = max(max_length, right - left + 1)

        return max_length


        