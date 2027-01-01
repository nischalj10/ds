# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # shortest path between two nodes is sum of length of right subtree and left 
        # subtree checked for each node because the diameter might not go through the
        # root. why? because a tree has no cycle and so every two nodes have only one 
        # to go to a given other node

        # but this would be O(N**2)

        # but we wouldn't check every node naively. we will only go down nodes that were
        # on the longer side of the prev root node.

        res = 0

        def maxDepth(node):
            if node is None:
                return 0

            max_depth_left = maxDepth(node.left)
            max_depth_right = maxDepth(node.right)

            nonlocal res
            res = max(res, max_depth_left + max_depth_right)

            return 1 + max(max_depth_left,max_depth_right)
        
        maxDepth(root)
        
        return res
            



        




