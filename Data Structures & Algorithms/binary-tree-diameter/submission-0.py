# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(node):
            nonlocal best
            if not node: return 0
            # print('node: ', node.val,'\nbest: ', best)
            left = height(node.left)
            right = height(node.right)
            best = max(best, left+right)
            return left + 1 if left > right else right + 1
        best = 0
        height(root)
        return best

        