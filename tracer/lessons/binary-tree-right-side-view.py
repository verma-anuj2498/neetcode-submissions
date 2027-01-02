LESSON = {
    'problem': 'Imagine standing to the right of a binary tree. Return the values of the nodes you can see, from top to bottom.',
    'example': 'Level by level: [1, 2, 3, 4, null, null, null, 5]\nAnswer: [1, 3, 4, 5]',
    'hints': ['How many nodes can you see on any one level?', 'It is not enough to keep walking to the right child. The left side can reach deeper than the right.', 'Read the tree level by level, and keep the last node of each level.'],
    'slow': 'Build the full list for every level, then take the last value from each list. It works, but it stores values you will never use.',
    'insight': 'From the right you see exactly one node per level: the rightmost one. Read level by level, left to right, and the last node you take from each level is the visible one.',
    'time': 'O(n): each node enters and leaves the queue once.',
    'memory': 'O(n) for the queue, which can hold a whole level.',
    'pattern': 'Breadth-first search, one level per round.',
    'spot': 'You need one thing from each level: the first, the last or the largest.',
    'related': ['level-order-traversal-of-binary-tree', 'depth-of-binary-tree', 'count-good-nodes-in-binary-tree'],
}

ARGS = [{"__tree": [1, 2, 3, 4, None, None, None, 5]}]
EXPECT = [1, 3, 4, 5]
VIEW = {"hide": ["root"], "ptr": {"q": [], "seen": []}}


class Solution:
    def rightSideView(self, root):
        if not root:
            return []
        q = deque([root])
        seen = []
        say("Start the queue with the root.")
        while q:
            size = len(q)
            say(f"{size} node(s) on this level. Only the last one can be seen.")
            for i in range(size):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                say(f"Take {node.val}. Its children join the back of the line.")
            seen.append(node.val)
            say(f"{node.val} was the last on its level, so it is visible.")
        return seen
