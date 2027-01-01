# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # each node gives six  options - 
        # choose between itself, its right subtree, its left subtree, it + both right/
        # left sub tree or one of them

        # go down the maximum path

        max_sum = 0

        def dfs(node):
            if node is None:
                return 0
            
            left_sum = dfs(node.left)
            right_sum = dfs(node.right)

            nonlocal max_sum

            max_sum = max(max_sum, node.val, left_sum, right_sum, node.val + left_sum + right_sum, node.val + left_sum, node.val + right_sum)

            return max(node.val, node.val + left_sum, node.val + right_sum)
        
        dfs(root)

        return max_sum