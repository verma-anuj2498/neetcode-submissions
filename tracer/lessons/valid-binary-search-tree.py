LESSON = {
    'problem': 'In a binary search tree, everything to the left of a node is smaller than it and everything to the right is larger. Decide whether a tree follows this rule.',
    'example': 'Level by level: [5, 3, 8, 1, 6]\nAnswer: false, because 6 sits to the left of 5',
    'hints': ['Is it enough to compare each node with its two children?', 'No. A node must also respect its grandparent and everything higher.', 'Give every node a range it must stay inside, and narrow the range as you go down.'],
    'slow': 'At each node, scan the whole left side for something too big and the whole right side for something too small. That visits the same nodes many times: O(n²).',
    'insight': 'Each node must fall strictly between two limits. Going left, the current value becomes the new upper limit. Going right, it becomes the new lower limit.',
    'time': 'O(n): each node is checked once.',
    'memory': 'O(h) for the recursion.',
    'pattern': 'Pass an allowed range down the tree.',
    'spot': 'A rule must hold against all ancestors, not just the parent.',
    'related': ['kth-smallest-integer-in-bst', 'count-good-nodes-in-binary-tree', 'lowest-common-ancestor-in-binary-search-tree'],
}

ARGS = [{"__tree": [5, 3, 8, 1, 6]}]
EXPECT = False
CALLS = True
VIEW = {"kind": {"call stack": "stack"}, "hide": ["root"]}


class Solution:
    def isValidBST(self, root):
        def valid(node, low, high):
            if not node:
                return True
            say(f"{node.val} must be between {low} and {high}.".replace("inf", "∞"))
            if not low < node.val < high:
                say(f"{node.val} is outside that range. This is not a search tree.")
                return False
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        answer = valid(root, float("-inf"), float("inf"))
        say(f"The answer is {answer}.")
        return answer
