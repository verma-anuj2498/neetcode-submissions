"""Sample input and drawing hints for each problem, keyed by the NeetCode folder name.

To add a newly solved problem, add one entry:
    "folder-name": p("Title", "Category", "Easy", "One-line summary.",
                     args=[...], expect=...),
Optional drawing hints:
    ptr={"nums": ["l", "r"]}   index variables drawn under an array, string or bar chart
    win={"s": ["l", "r"]}      shade the cells between two index variables
    kind={"st": "stack"}       draw a list as a stack, or heights as bars
    cursor={"board": ["i","j"]}  highlight a row/column in a grid
"""

def p(title, cat, level, summary, args=None, expect=None, method=None, cls="Solution", ops=None, init=(), **view):
    return dict(title=title, cat=cat, level=level, summary=summary, args=args, expect=expect,
                method=method, cls=cls, ops=ops, init=init, view=view)

def tree(values):
    return {"__tree": values}

def ref(value):
    return {"__ref": value}

def ll(values, cycle=None, random=None):
    extra = {} if random is None else {"random": random}
    return {"__list": values, "cycle": cycle, **extra}

AH, TP, SW, ST, BS, LL = ("Arrays & Hashing", "Two Pointers", "Sliding Window", "Stack",
                          "Binary Search", "Linked List")
CATEGORIES = [AH, TP, SW, ST, BS, LL, "Trees", "Tries", "Heap / Priority Queue", "Backtracking",
              "Graphs", "Advanced Graphs", "1-D DP", "2-D DP", "Greedy", "Intervals",
              "Math & Geometry", "Bit Manipulation", "Other"]

SUDOKU = [list(r) for r in ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
                            "7...2...6", ".6....28.", "...419..5", "....8..79"]]

PROBLEMS = {
  "duplicate-integer": p("Contains Duplicate", AH, "Easy", "Does any value appear more than once?",
      args=[[4, 1, 7, 3, 1]], expect=True, ptr={}),
  "is-anagram": p("Valid Anagram", AH, "Easy", "Do two words use exactly the same letters?",
      args=["racecar", "carrace"], expect=True),
  "two-integer-sum": p("Two Sum", AH, "Easy", "Find the two positions whose values add up to the target.",
      args=[[3, 4, 5, 6], 7], expect=[0, 1], ptr={"nums": ["i"]}),
  "anagram-groups": p("Group Anagrams", AH, "Medium", "Group words made of the same letters.",
      args=[["act", "pots", "tops", "cat"]], expect=[["act", "cat"], ["pots", "tops"]]),
  "top-k-elements-in-list": p("Top K Frequent Elements", AH, "Medium", "Return the k most common values.",
      args=[[1, 2, 2, 3, 3, 3], 2], expect=[3, 2]),
  "string-encode-and-decode": p("Encode and Decode Strings", AH, "Medium", "Pack a list of strings into one string and back.",
      ops=[["encode", [["neet", "code"]]], ["decode", ["$prev"]]], expect=["neet", "code"],
      ptr={"s": ["strt_indx", "end_indx"]}),
  "products-of-array-discluding-self": p("Product of Array Except Self", AH, "Medium", "For each position, multiply all the other values.",
      args=[[1, 2, 4, 6]], expect=[48, 24, 12, 8], ptr={"nums": ["i"], "left": ["i"], "right": ["i"], "ans": []}),
  "valid-sudoku": p("Valid Sudoku", AH, "Medium", "Check rows, columns and boxes for repeats.",
      args=[SUDOKU], expect=True, cursor={"board": ["i", "j"]}, ptr={"row": ["i"], "column": ["i"], "box": ["b_num"]}),
  "longest-consecutive-sequence": p("Longest Consecutive Sequence", AH, "Medium", "Length of the longest run of consecutive numbers.",
      args=[[2, 20, 4, 10, 3, 4, 5]], expect=4),
  "is-palindrome": p("Valid Palindrome", TP, "Easy", "Does the text read the same both ways, ignoring punctuation?",
      args=["Race, car!"], expect=True, ptr={"new_s": ["start", "end"]}),
  "two-integer-sum-ii": p("Two Sum II", TP, "Medium", "Find two values in a sorted array that add up to the target.",
      args=[[1, 2, 3, 4, 6, 9], 7], expect=[1, 5], ptr={"numbers": ["left", "right"]}),
  "three-integer-sum": p("3Sum", TP, "Medium", "Find every distinct triple that adds up to zero.",
      args=[[-1, 0, 1, 2, -1, -4]], expect=[[-1, -1, 2], [-1, 0, 1]], ptr={"nums": ["i", "left", "right"]}),
  "max-water-container": p("Container With Most Water", TP, "Medium", "Pick two bars that hold the most water.",
      args=[[1, 7, 2, 5, 4, 7, 3, 6]], expect=36, kind={"heights": "bars"}, ptr={"heights": ["l", "r"]}, win={"heights": ["l", "r"]}),
  "trapping-rain-water": p("Trapping Rain Water", TP, "Hard", "How much rain is caught between the bars?",
      args=[[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]], expect=9, kind={"height": "bars"}, ptr={"height": ["left", "right"]}),
  "buy-and-sell-crypto": p("Best Time to Buy and Sell Stock", SW, "Easy", "Best profit from one buy and one later sell.",
      args=[[10, 1, 5, 6, 7, 1]], expect=6, kind={"prices": "bars"}, ptr={"prices": ["i"]}),
  "longest-substring-without-duplicates": p("Longest Substring Without Repeating Characters", SW, "Medium", "Longest stretch with no repeated letter.",
      args=["zxyzxyz"], expect=3, ptr={"s": ["l", "r"]}, win={"s": ["l", "r"]}),
  "longest-repeating-substring-with-replacement": p("Longest Repeating Character Replacement", SW, "Medium", "Longest run of one letter after at most k changes.",
      args=["AAABABB", 1], expect=5, ptr={"s": ["l", "r"]}, win={"s": ["l", "r"]}),
  "permutation-string": p("Permutation in String", SW, "Medium", "Does the second string contain a rearrangement of the first?",
      args=["abc", "lecabee"], expect=True, ptr={"s2": ["l", "i"]}, win={"s2": ["l", "i"]}),
  "minimum-window-with-characters": p("Minimum Window Substring", SW, "Hard", "Shortest stretch of s that covers every letter of t.",
      args=["OUZODYXAZV", "XYZ"], expect="YXAZ", ptr={"s": ["l", "r"]}, win={"s": ["l", "r"]}),
  "sliding-window-maximum": p("Sliding Window Maximum", SW, "Hard", "Largest value in each window of size k.",
      args=[[1, 2, 1, 0, 4, 2, 6], 3], expect=[2, 2, 4, 4, 6], ptr={"nums": ["l", "r"]}, win={"nums": ["l", "r"]}),
  "validate-parentheses": p("Valid Parentheses", ST, "Easy", "Are all brackets closed in the right order?",
      args=["([{}])"], expect=True, kind={"st": "stack"}),
  "minimum-stack": p("Min Stack", ST, "Medium", "A stack that can report its minimum instantly.", cls="MinStack",
      ops=[["push", [1]], ["push", [2]], ["push", [0]], ["getMin", []], ["pop", []], ["top", []], ["getMin", []]],
      expect=1, kind={"self.items": "stack", "self.min_items": "stack"}),
  "evaluate-reverse-polish-notation": p("Evaluate Reverse Polish Notation", ST, "Medium", "Evaluate a postfix arithmetic expression.",
      args=[["1", "2", "+", "3", "*", "4", "-"]], expect=5, kind={"st": "stack"}, hide=["sym"]),
  "daily-temperatures": p("Daily Temperatures", ST, "Medium", "How many days until a warmer one?",
      args=[[30, 38, 30, 36, 35, 40, 28]], expect=[1, 4, 1, 2, 1, 0, 0], kind={"stack": "stack", "temperatures": "bars"},
      ptr={"temperatures": ["i"], "op": ["i", "popped_index"]}),
  "car-fleet": p("Car Fleet", ST, "Medium", "How many groups of cars arrive at the target?",
      args=[10, [4, 1, 0, 7], [2, 2, 1, 1]], expect=3, kind={"st": "stack"}),
  "largest-rectangle-in-histogram": p("Largest Rectangle in Histogram", ST, "Hard", "Largest rectangle that fits under the bars.",
      args=[[7, 1, 7, 2, 2, 4]], expect=8, kind={"heights": "bars", "st": "stack"}, ptr={"heights": ["i", "start"]}),
  "binary-search": p("Binary Search", BS, "Easy", "Find a value in a sorted array.",
      args=[[-1, 0, 2, 4, 6, 8, 10], 8], expect=5, ptr={"nums": ["start", "mid", "end"]}, win={"nums": ["start", "end"]}),
  "search-2d-matrix": p("Search a 2D Matrix", BS, "Medium", "Find a value in a sorted grid.",
      args=[[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 13], expect=True,
      cursor={"matrix": ["i", None]}, ptr={"lst": ["start", "mid", "end"]}, win={"lst": ["start", "end"]}),
  "eating-bananas": p("Koko Eating Bananas", BS, "Medium", "Slowest eating speed that finishes in h hours.",
      args=[[1, 4, 3, 2], 9], expect=2),
  "find-minimum-in-rotated-sorted-array": p("Find Minimum in Rotated Sorted Array", BS, "Medium", "Smallest value in a rotated sorted array.",
      args=[[3, 4, 5, 6, 1, 2]], expect=1, ptr={"nums": ["l", "m", "r"]}, win={"nums": ["l", "r"]}),
  "find-target-in-rotated-sorted-array": p("Search in Rotated Sorted Array", BS, "Medium", "Find a value in a rotated sorted array.",
      args=[[3, 4, 5, 6, 1, 2], 1], expect=4, ptr={"nums": ["l", "mid", "r"]}, win={"nums": ["l", "r"]}),
  "time-based-key-value-store": p("Time Based Key-Value Store", BS, "Medium", "Look up the newest value at or before a time.", cls="TimeMap",
      ops=[["set", ["foo", "bar", 1]], ["set", ["foo", "bar2", 4]], ["set", ["foo", "bar3", 7]], ["get", ["foo", 5]]],
      expect="bar2", ptr={"lst": ["l", "m", "r"]}, win={"lst": ["l", "r"]}),
  "median-of-two-sorted-arrays": p("Median of Two Sorted Arrays", BS, "Hard", "Median of two sorted arrays without merging them.",
      args=[[1, 3, 8], [2, 4, 6, 9]], expect=4, ptr={"A": ["i"], "B": ["j"]}, hide=["nums1", "nums2"]),
  "reverse-a-linked-list": p("Reverse Linked List", LL, "Easy", "Flip every arrow in the list.",
      args=[ll([0, 1, 2, 3])], expect=[3, 2, 1, 0]),
  "merge-two-sorted-linked-lists": p("Merge Two Sorted Lists", LL, "Easy", "Weave two sorted lists into one.",
      args=[ll([1, 2, 4]), ll([1, 3, 5])], expect=[1, 1, 2, 3, 4, 5]),
  "linked-list-cycle-detection": p("Linked List Cycle", LL, "Easy", "Does the list loop back on itself?",
      args=[ll([1, 2, 3, 4], cycle=1)], expect=True),
  "reorder-linked-list": p("Reorder List", LL, "Medium", "Alternate nodes from the front and the back.",
      args=[ll([2, 4, 6, 8, 10])], expect=[2, 10, 4, 8, 6]),
  "remove-node-from-end-of-linked-list": p("Remove Nth Node From End of List", LL, "Medium", "Delete the n-th node counting from the end.",
      args=[ll([1, 2, 3, 4]), 2], expect=[1, 2, 4]),
  "copy-linked-list-with-random-pointer": p("Copy List with Random Pointer", LL, "Medium", "Clone a list whose nodes also point to random nodes.",
      args=[ll([3, 7, 4, 5], random=[None, 3, 0, 1])], expect=[[3, None], [7, 3], [4, 0], [5, 1]]),
  "add-two-numbers": p("Add Two Numbers", LL, "Medium", "Add two numbers stored as lists of digits.",
      args=[ll([4, 7, 9]), ll([8, 5])], expect=[2, 3, 0, 1]),
  "find-duplicate-integer": p("Find the Duplicate Number", LL, "Medium", "Find the repeated value using no extra memory.",
      args=[[1, 3, 4, 2, 2]], expect=2, ptr={"nums": ["slow", "fast"]}),
  "lru-cache": p("LRU Cache", LL, "Medium", "A fixed-size cache that drops the least recently used key.", cls="LRUCache", init=[2],
      ops=[["put", [1, 1]], ["put", [2, 2]], ["get", [1]], ["put", [3, 3]], ["get", [2]], ["get", [3]]], expect=3),
  "merge-k-sorted-linked-lists": p("Merge K Sorted Lists", LL, "Hard", "Merge several sorted lists into one.",
      args=[[ll([1, 4, 5]), ll([1, 3]), ll([2, 6])]], expect=[1, 1, 2, 3, 4, 5, 6]),
  "reverse-nodes-in-k-group": p("Reverse Nodes in K-Group", LL, "Hard", "Reverse a linked list k nodes at a time.",
      args=[ll([1, 2, 3, 4, 5, 6, 7]), 3], expect=[3, 2, 1, 6, 5, 4, 7]),
  "invert-a-binary-tree": p("Invert Binary Tree", "Trees", "Easy", "Mirror a binary tree.",
      args=[tree([4, 2, 7, 1, 3, 6, 9])], expect=[4, 7, 2, 9, 6, 3, 1]),
  "depth-of-binary-tree": p("Maximum Depth of Binary Tree", "Trees", "Easy", "Find how many levels a tree has.",
      args=[tree([3, 9, 20, None, None, 15, 7])], expect=3),
  "binary-tree-diameter": p("Diameter of Binary Tree", "Trees", "Easy", "Find the longest path between two nodes.",
      args=[tree([1, 2, 3, 4, 5])], expect=3),
  "balanced-binary-tree": p("Balanced Binary Tree", "Trees", "Easy", "Check that no subtree leans by more than one level.",
      args=[tree([1, 2, 3, 4, None, None, None, 5])], expect=False),
  "same-binary-tree": p("Same Tree", "Trees", "Easy", "Check two trees are identical.",
      args=[tree([5, 3, 8, 1]), tree([5, 3, 8, None, 1])], expect=False),
  "subtree-of-a-binary-tree": p("Subtree of Another Tree", "Trees", "Easy", "Find one tree inside another.",
      args=[tree([3, 4, 5, 1, 2]), tree([4, 1, 2])], expect=True, method="isSubtree"),
  "lowest-common-ancestor-in-binary-search-tree": p("Lowest Common Ancestor of a BST", "Trees", "Medium", "Find where the paths to two nodes split.",
      args=[tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]), ref(3), ref(5)], expect=[4, 3, 5]),
  "level-order-traversal-of-binary-tree": p("Binary Tree Level Order Traversal", "Trees", "Medium", "List a tree's values level by level.",
      args=[tree([3, 9, 20, None, None, 15, 7])], expect=[[3], [9, 20], [15, 7]]),
  "binary-tree-right-side-view": p("Binary Tree Right Side View", "Trees", "Medium", "List what you see looking at a tree from the right.",
      args=[tree([1, 2, 3, 4, None, None, None, 5])], expect=[1, 3, 4, 5]),
  "count-good-nodes-in-binary-tree": p("Count Good Nodes in Binary Tree", "Trees", "Medium", "Count nodes that nothing above them beats.",
      args=[tree([3, 1, 4, 3, None, 1, 5])], expect=4),
  "valid-binary-search-tree": p("Validate Binary Search Tree", "Trees", "Medium", "Check that every node respects all the nodes above it.",
      args=[tree([5, 3, 8, 1, 6])], expect=False, method="isValidBST"),
  "kth-smallest-integer-in-bst": p("Kth Smallest Element in a BST", "Trees", "Medium", "Find the k-th value in sorted order.",
      args=[tree([5, 3, 8, 2, 4]), 3], expect=4),
}
