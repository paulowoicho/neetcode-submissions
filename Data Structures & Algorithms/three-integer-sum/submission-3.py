class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums = sorted(nums)

        def get_two_sums(target: int, candidates: List[int]) -> List[int]:
            print(candidates)
            pairs = []
            left_idx, right_idx = 0, len(candidates) - 1
            while left_idx < right_idx:
                left_num = candidates[left_idx]
                right_num = candidates[right_idx]

                if pairs and pairs[-1][0] == left_num:
                    left_idx += 1
                    continue
                
                if pairs and pairs[-1][1] == right_num:
                    right_idx -= 1
                    continue

                if left_num + right_num == target:
                    pairs.append([left_num, right_num])
                    right_idx -= 1
                    left_idx += 1
                elif left_num + right_num < target:
                    # Numbers are too small to reach target, 
                    # So we try a bigger one to the right of
                    # right index
                    left_idx += 1
                elif left_num + right_num > target:
                    # Numbers are bigger than target, so we trim it down
                    right_idx -= 1
            
            return pairs
        
        results = []
        for idx, num in enumerate(nums):
            if num > 0:
                continue
            
            if idx > 0 and nums[idx - 1] == nums[idx]:
                continue

            two_sums = get_two_sums(0-num, nums[idx+1:])
            for two_sum in two_sums:
                three_sum = two_sum + [num]
                results.append(three_sum)
        
        return results
