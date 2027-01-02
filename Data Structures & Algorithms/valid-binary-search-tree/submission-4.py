# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def validate_node(self, left_boundary, node, right_boundary):
        if not node: return True
        
        # if left_boundary > node.val or node.val > right_boundary:
        if not(right_boundary > node.val and node.val > left_boundary):
            return False

        return (self.validate_node(left_boundary, node.left, node.val) and self.validate_node(node.val, node.right, right_boundary))

    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        return self.validate_node(float('-inf'), root, float('inf'))
        

        