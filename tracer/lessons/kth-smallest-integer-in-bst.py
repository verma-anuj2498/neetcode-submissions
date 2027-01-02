LESSON = {
    'problem': 'Given a binary search tree and a number k, return the k-th smallest value in it. Counting starts at 1.',
    'example': 'Level by level: [5, 3, 8, 2, 4], k = 3\nAnswer: 4',
    'hints': ['Where is the smallest value in a search tree?', 'Visit left side, then the node, then right side. What order do the values come out in?', 'Use a stack to walk in that order, and stop at the k-th value.'],
    'slow': 'Collect every value into a list, sort it and take position k. That costs O(n log n) and ignores that the tree is already ordered.',
    'insight': 'Reading left, node, right gives the values from smallest to largest. A stack remembers the nodes you passed on the way down. Each pop is the next value, so the k-th pop is the answer.',
    'time': 'O(h + k): go down the left side once, then take k values.',
    'memory': 'O(h) for the stack.',
    'pattern': 'In-order traversal with a stack.',
    'spot': 'A search tree and a question about sorted order.',
    'related': ['valid-binary-search-tree', 'lowest-common-ancestor-in-binary-search-tree', 'minimum-stack'],
}

ARGS = [{"__tree": [5, 3, 8, 2, 4]}, 3]
EXPECT = 4
VIEW = {"kind": {"st": "stack"}, "hide": ["root"]}


class Solution:
    def kthSmallest(self, root, k):
        st = []
        node = root
        while True:
            while node:
                st.append(node)
                say(f"Keep {node.val} for later and go left, where the smaller values are.")
                node = node.left
            node = st.pop()
            k -= 1
            say(f"{node.val} is the next smallest. {k} more to go.")
            if k == 0:
                return node.val
            node = node.right
