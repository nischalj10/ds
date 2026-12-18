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

            # first copy the current left and right values
            old_left = popped.left
            old_right = popped.right
            
            # append right in queue first then left
            if popped.right:
                queue.append(popped.right)
                #swap right in place with left
                popped.right = old_left
            if popped.left:
                queue.append(popped.left)
                #swap left in place with right
                popped.left = old_right

        return root