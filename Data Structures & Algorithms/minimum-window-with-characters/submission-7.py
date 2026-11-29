class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        if len(t) > len(s):
            return ""
        
        target = {}
        for ch in t:
            target[ch] = target.get(ch, 0) + 1
        
        start, lg = [-1, float("inf")]
        need = len(target)
        have = 0
        left = 0
        freq = {}
        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            if s[right] in target and freq[s[right]] == target[s[right]]:
                have += 1
            while have == need:
                if (right - left + 1) < lg:
                    start = left
                    lg = right - left + 1
                if s[left] in target and freq[s[left]] == target[s[left]]:
                    have -= 1
                freq[s[left]] -= 1
                left += 1
        return "" if lg == float("inf") else s[start : start + lg]
