# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # walk both lists. maintain a final list.
        # as we walk and encounter - we increment based on which one are we picking from
        # either lists.
        # brute force approach

        curr1 = list1
        curr2 = list2

        curr3 = None
        final_head = None

        while(curr1 and curr2):
            if curr1.val <= curr2.val:
                ele = curr1
                curr1 = curr1.next
            else:
                ele = curr2
                curr2 = curr2.next
            
            if not final_head:
                final_head = ele
                curr3 = final_head
            else:
                curr3.next = ele
                curr3 = curr3.next
        
        # check which of curr1/ curr2 are still non empty. append as is.

        if curr1:
            ele = curr1 
        else:
            ele = curr2
        
        if not final_head:
            final_head = ele
            curr3 = final_head
        else:
            curr3.next = ele
            curr3 = curr3.next

        return final_head



        