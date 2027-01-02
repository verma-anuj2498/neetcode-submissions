LESSON = {
    'problem': 'A node is good if no node on the path from the root down to it has a larger value. Count the good nodes.',
    'example': 'Level by level: [3, 1, 4, 3, null, 1, 5]\nAnswer: 4',
    'hints': ['What is the one fact about the path above that a node needs?', 'It does not need the whole path, only the largest value on it.', 'Pass that largest value down as you recurse, and update it on the way.'],
    'slow': 'For every node, walk its whole path from the root again and compare each value. On a tall, thin tree that is O(n²).',
    'insight': 'Carry the largest value seen so far down each branch. A node is good when its value is at least that large. Each branch gets its own copy, so one side never affects the other.',
    'time': 'O(n): each node is visited once.',
    'memory': 'O(h) for the recursion, where h is the height of the tree.',
    'pattern': 'Depth-first search that passes information downwards.',
    'spot': "Whether a node counts depends on its ancestors, not its children.",
    'related': ['valid-binary-search-tree', 'depth-of-binary-tree', 'binary-tree-right-side-view'],
}

ARGS = [{"__tree": [3, 1, 4, 3, None, 1, 5]}]
EXPECT = 4
CALLS = True
VIEW = {"kind": {"call stack": "stack"}, "hide": ["root"]}


class Solution:
    def goodNodes(self, root):
        def dfs(node, highest):
            if not node:
                return 0
            good = 1 if node.val >= highest else 0
            say(f"{node.val} is at least {highest}, the largest above it. Good." if good else f"{node.val} is below {highest}, which is higher up. Not good.")
            highest = max(highest, node.val)
            left = dfs(node.left, highest)
            right = dfs(node.right, highest)
            say(f"Done with {node.val}: {good + left + right} good node(s) in this part of the tree.")
            return good + left + right

        total = dfs(root, root.val)
        say(f"The answer is {total}.")
        return total
