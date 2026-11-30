class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        max_height = max(height)
        for water_height in range(max_height, 0, -1):  # max_height~1
            left = 0
            right = len(height) - 1
            for i in range(len(height)):
                if height[i] >= water_height:
                    left = i
                    break
            for i in range(len(height) - 1, -1, -1):
                if height[i] >= water_height:
                    right = i
                    break
            if water_height * (right - left) > max_area:
                max_area = water_height * (right - left)
        return max_area
