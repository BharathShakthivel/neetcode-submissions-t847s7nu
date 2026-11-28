class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # # Brute Force - Time - O(n2); Space - O(1)
        # max_area = 0
        # n = len(heights)
        # for i in range(n):
        #     l,r = i,i
        #     area = heights[i]
        #     max_area = max(area,max_area)
            
        #     while l > 0 and heights[l-1] >= heights[i]:
        #             l-=1
        #     while r < n-1 and heights[r+1] >= heights[i]:
        #             r+=1
        #     area *= (r-l)+1
        #     max_area = max(area,max_area)
        # return max_area

        #  Monotonic Stack
        # A monotonic stack is a stack whose elements stay in either increasing or 
        # decreasing order from bottom to top, letting you solve array boundary problems in O(n) time instead of O(n²)


        stack = []
        max_area = 0

        for i,h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index,height = stack.pop()
                max_area = max(max_area,height * (i - index))
                start = index
            stack.append((start,h))
        for i,h in stack:
            max_area = max(max_area,h * (len(heights) - i))
        return max_area