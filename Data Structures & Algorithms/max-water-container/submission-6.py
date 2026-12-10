class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #plan
        #use two pointers left and right
        #keep track of the maximum area using a variable. 
        #you only move the pointer whose height is less
        #but if they are equal just move one
        #for each movement, calculate the area and update the variable.
        #after the loop is done, return the max area stored in the variable. 

        #in calculating the area, we take the height of the shortest bar * (right - left) to prevent overflow

        #set two pointers
        left, right = 0, len(heights) - 1

        #keep track of area
        maxArea = 0

        while left < right:
            height = min(heights[left] , heights[right])

            #calculate the area
            currArea = height * (right - left)

            #update the area with the max
            maxArea = max(maxArea, currArea)

            if heights[left] < heights[right]:
                left += 1

            elif heights[left] > heights[right]:
                right -= 1
            
            else:
                left += 1

        return maxArea

'''
h 4

l 4
r 5

a 4
m 36'''

        
        