from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # we need to do bfs and search for the root node. the num of times we add to queue 
        # is the depth of the tree

        if root == None:
            return 0
        
        queue = deque()
        init_level = set()
        init_level.add(root)
        # print(f"init_level = {init_level}")
        queue.append(init_level)
        depth = 1

        while(queue):
            popped = queue.popleft()
            # print(f"popped = {popped}")
            curr_level = set()

            for node in popped:
                if node.left:
                    curr_level.add(node.left)
                if node.right:
                    curr_level
                depth += 1
            
            # print(f"curr_levle = {len(curr_level)}")

            if len(curr_level) == 0:
                break
            else:
                queue.append(curr_level)
        
        return depth
        



