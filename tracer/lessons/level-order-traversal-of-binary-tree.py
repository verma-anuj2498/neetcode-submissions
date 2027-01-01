LESSON = {
    'problem': 'Return the values of a binary tree level by level, from top to bottom and left to right, with one list per level.',
    'example': 'Level by level: [3, 9, 20, null, null, 15, 7]\nAnswer: [[3], [9, 20], [15, 7]]',
    'hints': ['Which structure serves things in the order they arrived?', 'While you read one level, its children join the back of the line. How do you know where the level ends?', "Note the queue's length before you start a level, and take out exactly that many."],
    'slow': 'Walk the tree once to find its height, then once more for each level to collect it. That revisits the upper nodes again and again.',
    'insight': 'A queue holds the nodes in the order they should be read. At the start of each round, everything in the queue belongs to one level, so its size tells you how many to take.',
    'time': 'O(n): each node enters and leaves the queue once.',
    'memory': 'O(n) for the queue, which can hold a whole level.',
    'pattern': 'Breadth-first search, one level per round.',
    'spot': 'The question mentions levels, rows, or the nearest node first.',
    'related': ['depth-of-binary-tree', 'invert-a-binary-tree', 'sliding-window-maximum'],
}

ARGS = [{"__tree": [3, 9, 20, None, None, 15, 7]}]
EXPECT = [[3], [9, 20], [15, 7]]
VIEW = {"hide": ["root"], "ptr": {"q": [], "op": [], "level": []}}


class Solution:
    def levelOrder(self, root):
        if not root:
            return []
        q = deque([root])
        op = []
        say("Start the queue with the root.")
        while q:
            size = len(q)
            level = []
            say(f"{size} node(s) are waiting. They make up the next level.")
            for i in range(size):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                say(f"Take {node.val} from the front. Its children join the back.")
            op.append(level)
            say(f"The level is complete: {level}.")
        return op
