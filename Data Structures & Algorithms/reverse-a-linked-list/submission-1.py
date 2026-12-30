# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while(curr):
            # get the ref to walk to the next one
            nxt = curr.next
            # set curr.next to prev
            curr.next = prev
            #increment prev and curr
            prev = curr
            curr = nxt

        return prev
