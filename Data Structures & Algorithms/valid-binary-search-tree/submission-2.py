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
                # print(f"node.left = {node.left.val}")
                if not node.left.val < node.val or not check(node.left):
                    return False
            
            if node.right:
                # print(f"node.right = {node.right.val}")
                if not node.right.val > node.val or not check(node.right):
                    return False
            
            return True
            
        return check(root)
        