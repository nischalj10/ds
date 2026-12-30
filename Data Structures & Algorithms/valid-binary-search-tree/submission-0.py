from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # do dfs - everything in my left sub tree should be smaller
        # everything in my right subtree should be bigger. 
        # do that recursively for each node

        # base case
        # no left or right. 

        def check(node):
            if not node.left and not node.right:
                # no children - leaf. valid node
                return True
            
            if node.left:
                if node.left.val < node.val and check(node.left):
                    return True
                else:
                    return False
            
            if node.right:
                if node.right.val > node.val and check(node.right):
                    return True
                else:
                    return False
            
        return check(root)
        