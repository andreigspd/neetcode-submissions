class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        stack = []
        water = 0
        for i, h in enumerate(height):
            while stack and h > height[stack[-1]]:
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                    min_height = min(h, height[left]) - height[mid]
                    width = i - left - 1
                    water += width * min_height
            stack.append(i)
        return water