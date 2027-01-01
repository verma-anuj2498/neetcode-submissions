LESSON = {
    'problem': 'Find the maximum depth of a binary tree: the number of nodes on the longest path from the root down to a leaf.',
    'example': 'Level by level: [3, 9, 20, null, null, 15, 7]\nAnswer: 3',
    'hints': ['If you knew the depth of the left and right subtrees, what would the depth of this node be?', 'You can also walk the tree yourself. What must you remember about each node you still have to visit?', 'Keep a stack of (node, depth) pairs and remember the biggest depth you see.'],
    'slow': 'Listing every root-to-leaf path and measuring each one stores far more than needed. Only the largest number matters.',
    'insight': 'Carry the depth with the node. A child is always one deeper than its parent, so a stack of (node, depth) pairs visits everything without recursion. The recursive form is one line: 1 + the larger depth of the two children.',
    'time': 'O(n): each node goes on the stack once.',
    'memory': 'O(n) at most for the stack.',
    'pattern': 'Depth-first search with your own stack.',
    'spot': 'You need something measured from the root down, such as depth or a path total.',
    'related': ['binary-tree-diameter', 'balanced-binary-tree', 'level-order-traversal-of-binary-tree'],
}

ARGS = [{"__tree": [3, 9, 20, None, None, 15, 7]}]
EXPECT = 3
VIEW = {"kind": {"st": "stack"}, "hide": ["root"]}


class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        st = [[root, 1]]
        res = 1
        say("Start the stack with the root at depth 1. Each entry is [node, depth].")
        while st:
            node, depth = st.pop()
            if node:
                res = max(res, depth)
                st.append([node.left, depth + 1])
                st.append([node.right, depth + 1])
                say(f"Visit {node.val} at depth {depth}. Best so far: {res}. Push both children one level deeper.")
        say(f"The stack is empty, so every node was visited. The deepest was {res}.")
        return res
