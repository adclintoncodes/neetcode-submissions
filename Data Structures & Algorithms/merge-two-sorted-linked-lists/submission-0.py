# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        #create a dummy node using the class def. above. to take care of the edge case of our output linked list. 
        #initiate a pointer curr, which will point to the dummy node
        #whilst both lists are not None:
        #compare list1 & list2 to see which is smaller:
        #point curr.next to the smaller of the two
        #and move smaller of the two's pointer to the next node in its list
        #move curr to the smaller of the two
        #keep iterating until both are none

        #When either of them points to null:
        #point curr.next to the one which is not null
        #Since they are already sorted. 

        dummy = ListNode()

        current = dummy

        while list1 and list2:
            if list1.val < list2.val:
                current.next = list1
                current = list1
                list1 = list1.next
            else:
                current.next = list2
                current = list2
                list2 = list2.next

        current.next = list1 or list2

        return  dummy.next