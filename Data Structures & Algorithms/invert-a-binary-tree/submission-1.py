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

        #traverse
        while(queue):
            popped = queue.popleft()

            if popped == None:
                return None

            print(f"popped = {popped.val}")

            # first copy the current left and right values
            old_left = popped.left if popped.left else None
            old_right = popped.right if popped.right else None
            
            # append right in queue first then left
            
            queue.append(popped.right)
            #swap right in place with left
            popped.right = old_left
        
            queue.append(popped.left)
            #swap left in place with right
            popped.left = old_right
        
        print(f"root = {root.val}")
        return root