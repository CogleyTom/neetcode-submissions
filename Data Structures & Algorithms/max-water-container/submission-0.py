class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Setup my two pointer
        left, right = 0, len(heights) - 1
        # Initialize result value
        result = 0

        while left <= right:
            # Calculate total area by taking minimum bar height times distance
            area = min(heights[left],heights[right]) * (right - left)
            # Store the max result of previous result compared to current area
            result = max(area, result)
            # If left bar is shorter than right move to right 
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return result