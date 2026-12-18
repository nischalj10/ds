from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # we have to construct array from root node - while travering it. 

        if root == None:
            return None

        queue = deque()
        queue.append(root)
        final_arr = []

        #traverse
        while(queue):
            popped = queue.popleft()

            if popped == None:
                continue

            # first copy the current left and right values
            old_left = popped.left if popped.left else None
            old_right = popped.right if popped.right else None
            
            # append right in queue first then left
            queue.append(popped.right)
            queue.append(popped.left)
            
            #swap right in place with left
            popped.right = old_left
            #swap left in place with right
            popped.left = old_right

            final_arr.append(popped)
            print(f"HERE {final_arr[0].val}")
        
        print(final_arr[0].val)

        return final_arr[0]