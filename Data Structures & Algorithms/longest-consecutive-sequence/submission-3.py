class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hash_set = {num for num in nums}

        max_sequence = 0
        for num in nums:
            prev = num - 1
            if prev in hash_set:
                continue
            else:
                current_sequence = 0
                current_num = num
                while current_num in hash_set:
                    current_sequence += 1
                    current_num += 1
                max_sequence = max(current_sequence, max_sequence)
        
        return max_sequence