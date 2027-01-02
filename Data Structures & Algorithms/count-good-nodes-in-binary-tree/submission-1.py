# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def count_good_nodes(self, node, maxx):
        if not node: return 0
        ans = 0
        if node.val >= maxx:
            ans = 1
            maxx = node.val
        return (ans + self.count_good_nodes(node.left, maxx) + self.count_good_nodes(node.right, maxx))

    def goodNodes(self, root: TreeNode) -> int:
        return self.count_good_nodes(root, root.val)

