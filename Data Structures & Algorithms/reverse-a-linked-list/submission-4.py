# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        #1. Initiate a node prev to a None value
        #2. Use two pointers to iterate through the list.
        #3. set the current to the first value in the list
        #4. point the pointer of the curr value to a temp value to keep the remaining nodes
        #5. set current.next = prev
        #6. set prev = current
        #7. set current back to temp

        prev = None

        curr = head
        
        while curr:    
            temp = curr.next

            curr.next = prev

            prev = curr

            curr = temp
            
        return prev





        
        