from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""
        
        count_t = Counter(t)
        window = dict()
        have, need = 0, len(count_t)

        res = [-1, -1]
        res_len = float("infinity")

        left = 0
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1
            if count_t.get(char, 0) == window[char]:
                have += 1
            
            while have == need:
                if res_len > right - left + 1:
                    res_len = right - left + 1
                    res = [left, right]
                
                window[s[left]] -= 1
                if s[left] in count_t and window[s[left]] < count_t[s[left]]:
                    have -= 1
                
                left += 1
        
        print(res)
        return s[res[0]:res[1]+1] if res_len != float("infinity") else ""