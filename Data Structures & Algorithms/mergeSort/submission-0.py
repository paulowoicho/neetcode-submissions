# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:

        if len(pairs) <= 1:
            return pairs

        middle = len(pairs) // 2

        left_array = self.mergeSort(pairs[:middle])
        right_array = self.mergeSort(pairs[middle:])

        pairs_idx = 0
        left_idx = 0
        right_idx = 0

        while left_idx < len(left_array) and right_idx < len(right_array):
            if left_array[left_idx].key <= right_array[right_idx].key:
                pairs[pairs_idx] = left_array[left_idx]
                left_idx += 1
            else:
                pairs[pairs_idx] = right_array[right_idx]
                right_idx += 1
            pairs_idx += 1
        
        if len(left_array) - left_idx == 0:
            pairs[pairs_idx:] = right_array[right_idx:]
        elif len(right_array) - right_idx == 0:
            pairs[pairs_idx:] = left_array[left_idx:]
        
        return pairs
        
