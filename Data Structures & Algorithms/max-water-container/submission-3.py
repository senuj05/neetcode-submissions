class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Result set to 0
        result = 0
        # set 2 pointers (left, and right)
        # left be the start and right be at the end
        left = 0
        right = len(heights)-1

        while left < right: #can not be equal and can not pass left
            area = min(heights[left],heights[right])*(right-left)
            result = max(result,area)

            if heights[left]<= heights[right]:
                left += 1
            else:
                right -= 1
        return result
