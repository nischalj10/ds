# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        res = True
        
        def heightSubTree(node):
            if node is None:
                return 0
            
            left_height = heightSubTree(node.left)
            right_height = heightSubTree(node.right)

            nonlocal res
            res = res and abs(left_height - right_height) <= 1

            return 1+ max(left_height, right_height)
        
        heightSubTree(root)
        
        return res
        
