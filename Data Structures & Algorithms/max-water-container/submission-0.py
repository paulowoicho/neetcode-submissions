class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left_idx, right_idx = 0, len(heights) - 1
        max_area = 0

        while left_idx < right_idx:

            left_wall = heights[left_idx]
            right_wall = heights[right_idx]

            area = min(left_wall, right_wall) * (right_idx - left_idx)
            max_area = max(area, max_area)

            if left_wall <= right_wall:
                left_idx += 1
            else:
                right_idx -= 1
        
        return max_area
        