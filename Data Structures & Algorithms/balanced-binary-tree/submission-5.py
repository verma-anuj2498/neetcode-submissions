# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def height(node):
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            # if abs(left - right) > 1 or left < 0 or right < 0:
            #     return -1
            return 1 + max(left, right)

        if not self.isBalanced(root.left):
            return False
        
        if not self.isBalanced(root.right):
            return False
        
        if abs(height(root.left)-height(root.right)) <= 1:
            return True
        
        return False
        # x = height(root)
        # return True if x>=0 else False
        