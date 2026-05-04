class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        lookup = dict()
        for idx, num in enumerate(nums):
            if num in lookup:
                return [lookup[num], idx]
            lookup[target-num] = idx
        