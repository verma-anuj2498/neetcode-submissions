# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        st = [[root, 1]]
        res = 1

        while st:
            node, depth = st.pop()

            if node:
                res = max(res, depth)
                st.append([node.left, depth + 1])
                st.append([node.right, depth + 1])
        return res

        # return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        
        
        # q = deque([root])
        # ctr = 0
        # while q:
        #     for i in range(len(q)):
        #         node = q.popleft()
        #         if node.left:
        #             q.append(node.left)
        #         if node.right:
        #             q.append(node.right)
        #     ctr += 1

        # return ctr

        