LESSON = {
    'problem': 'In a binary search tree, find the lowest node that has both p and q underneath it. A node counts as being underneath itself.',
    'example': 'Level by level: [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]\np = 3, q = 5\nAnswer: 4',
    'hints': ['In a binary search tree, where are the values smaller than a node? Where are the larger ones?', 'If p and q are both smaller than the current node, which way should you go?', 'The first node where they stop being on the same side is the answer.'],
    'slow': 'Find the path from the root to p and to q, then compare the two paths. That works in any binary tree but ignores the ordering that makes this one easy.',
    'insight': 'Start at the root. Both values smaller: go left. Both larger: go right. Otherwise the paths split here, or this node is p or q, so this is the lowest common ancestor.',
    'time': 'O(h): one path down the tree.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'Let the binary search tree order choose the direction.',
    'spot': 'A question about values in a binary search tree that only needs one way down.',
    'related': ['binary-search', 'same-binary-tree', 'depth-of-binary-tree'],
}

ARGS = [{"__tree": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]}, {"__ref": 3}, {"__ref": 5}]
INPUT = "root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 3, q = 5"
EXPECT = 4
VIEW = {}


def run(solution, root, p, q):
    return solution.lowestCommonAncestor(root, p, q).val


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        if p.val < root.val and q.val < root.val:
            say(f"{p.val} and {q.val} are both smaller than {root.val}, so go left.")
            return self.lowestCommonAncestor(root.left, p, q)
        if p.val > root.val and q.val > root.val:
            say(f"{p.val} and {q.val} are both larger than {root.val}, so go right.")
            return self.lowestCommonAncestor(root.right, p, q)
        say(f"{p.val} and {q.val} are no longer on the same side of {root.val}. It is the lowest common ancestor.")
        return root
