class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, mid, r = 0, int(len(nums) / 2), len(nums) - 1

        while l <= r:

            if target == nums[mid]:
                return mid

            if nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            elif nums[mid] <= nums[r]:
                if nums[mid] <= target < nums[l]:
                    l = mid + 1
                else:
                    r = mid - 1
            
            mid = int((r+l) / 2)
        
        return -1
            
        
            