# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            # print('return true as not p and not q')
            return True
        # if (not p and q) or (not q and p) or (p.val != q.val): 
        if not p or not q or p.val != q.val:
            return False
            # print(f'p.val: {p.val}, qval: {q.val}')
        l = self.isSameTree(p.left, q.left)
        r = self.isSameTree(p.right, q.right)
        
        # print(f'l: {l}, r: {r}')
        return l and r
        # if not l or not r:
        #     return False


        