class Solution:
    def search(self, nums: List[int], target: int) -> int:


        #plan
        #set two pointers left and right!
        #left = 0, and right = num/2
        #if right > target
        #discard all items to the left. 
        #by updating the left pointer to right. left = right
        #and updating right to left + left/2 is alwo 
        #if not greater than target,
        #set left = right/2

        #implement this

        right = len(nums) - 1
        left = 0
        

        while left <= right:
            mid = (left + right) // 2  

            if nums[mid] == target:
                return mid

            elif nums[mid] > target:
                right = mid - 1

            elif nums[mid] < target:
                left = mid + 1

        return -1