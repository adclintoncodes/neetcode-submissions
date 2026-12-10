class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

#         #sort the list
#         #initiate a for loop over all the numbers < 0 (negative numbers)
#         #initiate two pointers mid, and right over all the positive values
#         #for the first iteration of the for loop, set target to be equal to the negative of that particular number
#         #now initiate the while loop, given that always, left < right
#         #if the summ of left & right values are greater than target, decrease the right pointer by 1
#         #else if the sum is less than target, increase the value of left by 1
#         #however, if the sum is equal to target, then append the values of the initial value in the for loop, and those at the two pointers in a list. and append this 3-length list into result. 

#         input_array = sorted(nums)
#         print(input_array)
        
#         #return value
#         result = []

#         #length of array
#         n = len(nums)

#         #set a for loop which runs over half of the length of the list seemingly(negative-numbers)
#         # mid = n//2
#         for i in range(n):
#             #append the current index into a mini_list
#             mini_list = [input_array[i]]

#             #set left and right pointer
#             left = i + 1 
#             right = n - 1

#             #set the target to be the negative of the current value
#             target = -input_array[i]

#             #initiate the while loop
#             while left < right:
#                 curr_sum = input_array[left] + input_array[right]

#                 if curr_sum == target:
#                     mini_list.append(input_array[left])
#                     mini_list.append(input_array[right])

#                     #append mini_list into the main list
#                     if mini_list not in result:
#                         result.append(mini_list)

#                     #break out since you successfully found a mini-list
#                     break

#                 #if current sum is greater, reduce the right pointer. 
#                 elif curr_sum > target:
#                     right -= 1

#                 #if less, increase the left pointer.
#                 elif curr_sum < target:
#                     left += 1

#         return result

#         #there is a bug, where the output will contain duplicate triplets. 
#         #fix: convert this list, which contains duplicates into a set to eliminate all duplicate element
#         #and then convert back to a list, and return this list

        #sort nums
        nums.sort()

        res = []

        #initiate for loop over the length of nums
        for i, a in enumerate(nums):
            #break right away if the first item is greater than 0. implies no way to get 0. since sorted 
            if a > 0:
                break

            #check duplicates by moving on to the next index if we see any
            if i > 0 and a == nums[i-1]:
                continue
            
            #initiate two pointers with a while loop to look for the other two pairs
            left, right = i+1, len(nums) - 1

            while left < right:
                threeSum = a + nums[left] + nums[right]

                if threeSum > 0:
                    right -= 1

                elif threeSum < 0:
                    left += 1
                
                else:
                    res.append([a, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    #still check for duplicates once again.(at the two positions) 
                    while nums[left] == nums[left-1] and left < right:
                        left += 1
        return res



                



 




            


        