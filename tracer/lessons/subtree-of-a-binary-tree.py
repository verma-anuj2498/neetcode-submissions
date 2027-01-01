LESSON = {
    'problem': 'Given a tree root and a smaller tree subRoot, decide whether some node of root, together with everything below it, is identical to subRoot.',
    'example': 'root: [3, 4, 5, 1, 2]\nsubRoot: [4, 1, 2]\nAnswer: true',
    'hints': ['You already know how to check whether two trees are identical.', 'Which nodes of the big tree could be the top of a match?', 'Try every node: compare from there, and if that fails look in the left and then the right side.'],
    'slow': 'Turn both trees into text, including empty spots, and search for one inside the other. It is fast but fiddly: separators matter, or 12 can look like 2.',
    'insight': "Split the job in two. One function checks 'are these two trees the same?'. The other walks the big tree and asks that question at each node until one says yes.",
    'time': 'O(m × n) in the worst case, for trees of m and n nodes.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'A helper that compares, inside a search over every node.',
    'spot': 'You are looking for one structure inside another.',
    'related': ['same-binary-tree', 'invert-a-binary-tree', 'depth-of-binary-tree'],
}

ARGS = [{"__tree": [3, 4, 5, 1, 2]}, {"__tree": [4, 1, 2]}]
EXPECT = True
VIEW = {"title": "root (left tree) and subRoot (right tree)"}


class Solution:
    def isSubtree(self, root, subRoot):
        if not root:
            return False
        say(f"Could a match start at {root.val}? Compare from here.")
        if self.sameTree(root, subRoot):
            say(f"The whole subtree at {root.val} matches. Answer: True.")
            return True
        say(f"No match at {root.val}. Look in its left side, then its right.")
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def sameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            say(f"Comparing: {p.val if p else 'nothing'} against {q.val if q else 'nothing'}. Different.")
            return False
        say(f"Comparing: {p.val} equals {q.val}.")
        return self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)
