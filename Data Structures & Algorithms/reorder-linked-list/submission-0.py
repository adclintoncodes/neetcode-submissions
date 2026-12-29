# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #find the approximate middle of the list using the fast and slow pointer approach
        #set the middle node to none, forming the left linked-list
        #reverse the right part of the linked list. 
        #reorder the list by using the pointers to point to point in the order of the question. 
        #L0 -> Ln -> L1 -> Ln-1 ->L2...
        
        #find the middle
        slow, fast = head, head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        

        #reverse right linked list
        second = slow.next
        prev = None

        #set end of left linked list to None
        slow.next = None

        #iterate through and reverse the linked list. 
        while second:
            temp =  second.next
            second.next = prev
            prev = second
            second = temp
        
        #reorder right & left linked list.
        first, second = head, prev
        while second:
            #initiate temporary pointers to keep the rest of the nodes after reshuffling
            first_temp, second_temp = first.next, second.next
            first.next = second
            second.next = first_temp
            first, second = first_temp, second_temp


            



           
        






        