LESSON = {
    'problem': 'The diameter is the number of edges on the longest path between any two nodes. The path does not have to pass through the root.',
    'example': 'Level by level: [1, 2, 3, 4, 5]\nAnswer: 3 (for example 4 → 2 → 1 → 3)',
    'hints': ['Every path has one highest node, where it turns from going up to going down. What is the longest path that turns at a given node?', 'It uses the height of the left side plus the height of the right side.', 'Compute heights bottom-up, and update a best answer at every node on the way.'],
    'slow': 'At every node, measure both heights from scratch. The same subtrees are measured again and again: O(n²).',
    'insight': 'One height calculation can do both jobs. Each call returns its height to its parent, and on the side records left + right, the longest path that bends at this node.',
    'time': 'O(n): each node is handled once.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'Return one thing to the parent, record another in a shared best.',
    'spot': 'The answer may sit anywhere in the tree, not only at the root.',
    'related': ['depth-of-binary-tree', 'balanced-binary-tree', 'trapping-rain-water'],
}

ARGS = [{"__tree": [1, 2, 3, 4, 5]}]
EXPECT = 3
CALLS = True
VIEW = {"kind": {"call stack": "stack"}, "hide": ["root"]}


class Solution:
    def diameterOfBinaryTree(self, root):
        best = 0

        def height(node):
            nonlocal best
            if not node:
                return 0
            say(f"Go down into {node.val}. First find the heights below it.")
            left = height(node.left)
            right = height(node.right)
            best = max(best, left + right)
            say(f"At {node.val}: left {left}, right {right}. Path bending here = {left + right}, best = {best}. Report height {1 + max(left, right)}.")
            return 1 + max(left, right)

        height(root)
        say(f"Every node has had its turn as the bend. The diameter is {best}.")
        return best
