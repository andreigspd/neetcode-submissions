class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0
        if k >= len(s):
            return s
        
        max_len = -1
        max_freq = -1
        freq = {}
        left = 0
        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            if freq[s[right]] > max_freq:
                max_freq = freq[s[right]]
            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1
            max_len = max(max_len, right - left + 1)
        return max_len