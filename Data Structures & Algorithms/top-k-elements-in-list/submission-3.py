class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        max_freq = max(freq.values())
        buckets = [[] for i in range(max_freq + 1)]

        for key, val in freq.items():
            buckets[val].append(key)
        ans = []
        for f in range(max_freq, 0, -1):
            for val in buckets[f]:
                if k == 0:
                    return ans
                ans.append(val)
                k -= 1
        return ans
