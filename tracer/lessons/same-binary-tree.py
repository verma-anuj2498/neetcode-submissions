LESSON = {
    'problem': 'Given two binary trees, decide whether they are identical: the same shape and the same values.',
    'example': 'p: [5, 3, 8, 1]\nq: [5, 3, 8, null, 1]\nAnswer: false',
    'hints': ['Compare the two roots first. What else has to match?', 'What should happen when both spots are empty? When only one is?', 'Walk both trees together: same value, same left subtrees, same right subtrees.'],
    'slow': 'Write each tree out as a list and compare the lists. It works only if you also record the empty spots, and it builds two lists before finding even the first difference.',
    'insight': 'Move through both trees in step. Two empty spots match. One empty spot, or two different values, do not. Otherwise the answer depends on the two pairs of children.',
    'time': 'O(n), where n is the size of the smaller tree.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'Recurse on two trees at once.',
    'spot': 'You compare structure, not just the set of values.',
    'related': ['subtree-of-a-binary-tree', 'invert-a-binary-tree', 'balanced-binary-tree'],
}

ARGS = [{"__tree": [5, 3, 8, 1]}, {"__tree": [5, 3, 8, None, 1]}]
EXPECT = False
CALLS = True
VIEW = {"kind": {"call stack": "stack"}, "title": "p (left tree) and q (right tree)"}


class Solution:
    def isSameTree(self, p, q):
        if not p and not q:
            say("Both spots are empty. That is a match.")
            return True
        if not p or not q or p.val != q.val:
            say(f"{p.val if p else 'Nothing'} on one side, {q.val if q else 'nothing'} on the other. The trees differ.")
            return False
        say(f"Both are {p.val}. Now compare their left children, then their right.")
        l = self.isSameTree(p.left, q.left)
        r = self.isSameTree(p.right, q.right)
        say(f"Back at {p.val}: left matches is {l}, right matches is {r}.")
        return l and r
