LESSON = {
    'problem': "Flip a binary tree into its mirror image: every node's left and right children swap places.",
    'example': 'Level by level: [4, 2, 7, 1, 3, 6, 9]\nAnswer: [4, 7, 2, 9, 6, 3, 1]',
    'hints': ['What has to happen at one single node?', 'Swapping the two children of the root moves whole subtrees. Is the inside of each subtree mirrored yet?', 'Swap at this node, then ask the same function to do its left and its right.'],
    'slow': 'Building a brand new mirrored tree works, but copies every node for no reason. You only need to change which side each child hangs on.',
    'insight': 'A mirrored tree is a node with its children swapped, where each child is mirrored in the same way. That sentence is already the recursive solution.',
    'time': 'O(n): each node is visited once.',
    'memory': 'O(h) for the recursion, where h is the height of the tree.',
    'pattern': 'Do one small thing at a node, then recurse on both children.',
    'spot': 'The same change must happen at every node of a tree.',
    'related': ['same-binary-tree', 'depth-of-binary-tree', 'subtree-of-a-binary-tree'],
}

ARGS = [{"__tree": [4, 2, 7, 1, 3, 6, 9]}]
EXPECT = [4, 7, 2, 9, 6, 3, 1]
CALLS = True
VIEW = {"kind": {"call stack": "stack"}}


class Solution:
    def invertTree(self, root):
        if not root:
            return None
        say(f"At node {root.val}. Its two children are about to change sides.")
        root.left, root.right = root.right, root.left
        say(f"Swapped at {root.val}. Each whole subtree moved with its child.")
        self.invertTree(root.left)
        self.invertTree(root.right)
        say(f"Everything under {root.val} is now mirrored. Return to the caller.")
        return root
