# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #initiate a dummy node
        dummy = ListNode(0, head)
        left = dummy
        right = head
        #and use two pointers left and right, such that the difference b/n left & right is n
        
        #initiate right to position n
        while n > 0 and right:
            right = right.next
            n -= 1 
        
        #shift right and left, until right reaches the end.(which will make it remove from the end)
        while right:
            left = left.next
            right = right.next 
        
        #delete the n-th from the end, which happens to land to left
        left.next = left.next.next

        #return the list
        return dummy.next
        
            


        








