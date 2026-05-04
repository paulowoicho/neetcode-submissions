class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0

        paths = {num for num in nums}
        smallest = nums[0]
        biggest = nums[0]

        for num in nums[1:]:
            if num < smallest:
                smallest = num
            if num > biggest:
                biggest = num
        
        max_sequence = 0
        current_sequence = 0
        while smallest <= biggest:
            if smallest in paths:
                current_sequence += 1
                print(smallest, current_sequence)
            else:
                max_sequence = max(current_sequence, max_sequence)
                current_sequence = 0
            smallest += 1
        
        return max(max_sequence, current_sequence)
        