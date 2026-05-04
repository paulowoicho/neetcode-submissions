from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        lookup = defaultdict(list)

        for string in strs:
            str_tuple = tuple(sorted(string))
            lookup[str_tuple].append(string)
        
        return [v for k, v in lookup.items()]
        