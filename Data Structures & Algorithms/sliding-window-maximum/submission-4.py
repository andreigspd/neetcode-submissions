class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        if len(nums) <= k:
            return [max(nums)]
        if k == 1:
            return nums
        import heapq
        q = []

        ans = []
        left = 0
        for i in range(len(nums)):
            heapq.heappush_max(q, (nums[i], i))
            if i < k - 1:
                continue
            top = heapq.heappop_max(q)
            while top[1] < left:
                top = heapq.heappop_max(q)
            ans.append(top[0])
            heapq.heappush_max(q, top)
            left += 1
        return ans
            