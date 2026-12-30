# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        try:
            nxt = curr.next
        except:
            nxt = None
        prev = None

        while(curr):
            # set curr.next to prev
            curr.next = prev
            #increment prev, curr and nxt in order as the depend on the prior
            prev = curr
            curr = nxt
            try:
                nxt = curr.next
            except:
                nxt = None

        return prev
