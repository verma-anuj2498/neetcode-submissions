# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # print(f'p {p.val}\nq {q.val}\nr {root.val} {p.val == root.val}')
        if p.val == root.val or q.val == root.val:
            return root
        

        if p.val < root.val < q.val or q.val < root.val < p.val:
            # print('val: ', root.val)
            return root
        
        if p.val < root.val and q.val < root.val:
            l = self.lowestCommonAncestor(root.left, p, q)
            return l
        
        if p.val > root.val and q.val > root.val:
            r = self.lowestCommonAncestor(root.right, p, q)
            return r
        