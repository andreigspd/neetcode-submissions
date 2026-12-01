class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        if not heights:
            return 0
        stack = []
        heights = heights + [0]
        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                x = stack.pop()
                lenght = i - stack[-1] - 1 if stack else i
                area = heights[x] * lenght 
                max_area = max(max_area, area) 

            stack.append(i)
        return max_area