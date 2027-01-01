LESSON = {
    'problem': 'A tree is balanced if, at every node, the heights of the left and right subtrees differ by at most 1. Decide whether a tree is balanced.',
    'example': 'Level by level: [1, 2, 3, 4, null, null, null, 5]\nAnswer: false',
    'hints': ['What do you need to know about the two children to judge one node?', 'Checking with a separate height function at every node repeats work. Can one call give you both the height and the verdict?', "Return the height, or -1 as a signal meaning 'already unbalanced'."],
    'slow': 'For each node, check both children, then measure both heights again. It is correct and easy to write, but measures the same subtrees many times: O(n²) on a lopsided tree.',
    'insight': 'Work from the bottom up. Each call returns its height, and returns -1 the moment something below is out of balance. The -1 travels straight up without more measuring.',
    'time': 'O(n): each node is visited once.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'Bottom-up recursion with a special value for failure.',
    'spot': "A property must hold at every node and depends on the subtrees' heights.",
    'related': ['depth-of-binary-tree', 'binary-tree-diameter', 'same-binary-tree'],
}

ARGS = [{"__tree": [1, 2, 3, 4, None, None, None, 5]}]
EXPECT = False
CALLS = True
VIEW = {"kind": {"call stack": "stack"}, "hide": ["root"]}


class Solution:
    def isBalanced(self, root):
        def height(node):
            if not node:
                return 0
            say(f"Go down into {node.val}.")
            left = height(node.left)
            right = height(node.right)
            if left < 0 or right < 0 or abs(left - right) > 1:
                say(f"At {node.val}: left {left}, right {right}. Out of balance here or below, so report -1.")
                return -1
            say(f"At {node.val}: left {left}, right {right}. Fine, report height {1 + max(left, right)}.")
            return 1 + max(left, right)

        balanced = height(root) >= 0
        say(f"The root reported {'a height' if balanced else '-1'}, so the answer is {balanced}.")
        return balanced
