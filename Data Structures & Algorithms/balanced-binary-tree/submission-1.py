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
        

        # lh = rh = 0
        def height(node):
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            if left - right > 1 or right - left > 1 or left == -1 or right == -1:
                return -1
            return 1 + max(left, right)
            # nonlocal lh
            # nonlocal rh
            # print(f'root: {node.val}')
            # if node.left:
            #     left = height(node.left)
            #     print(f'left: {node.left.val}')
            #     lh += 1

            # if node.right:
            #     right = height(node.right)
            #     print(f'right: {node.right.val}')
            #     rh += 1

            # print('*'*15)
            # print(f'lh: {lh} rh: {rh}')
            # print('*'*15)
        x = height(root)
        # print('x',x)
        return True if x>=0 else False
        # return True if lh - rh <= 1 or rh - lh >= 1 else False
        