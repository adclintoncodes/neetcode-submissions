class Solution:
    def findMin(self, nums: List[int]) -> int:

        #since the rotation introduces, two sorted arrays parted by the rotation in the same array,
        #you could use binary search to look for the smallest number


        #only discarding parts where the midlle value is greater than left, or less than right
        #keep track of min whilst doing that.

        #set the left & right pointers
        l, r = 0, len(nums) - 1

        #keep track of min (initialize it to the biggest number posible)
        mini = 1001



            

        while l <= r:

            if nums[l] < nums[r]:
                mini = min(mini, nums[l])
                break

            mid = (l + r) // 2

            #update mini with the least possible value
            mini = min(mini, nums[mid])

            #discard all lefts, if mid is greater them.
            if nums[mid] >= nums[l]:
                l = mid + 1

            elif nums[mid] <= nums[r]:
                r = mid - 1
        return mini







