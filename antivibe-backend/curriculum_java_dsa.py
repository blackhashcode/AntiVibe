"""Java track 3: Data Structures & Algorithms in Java."""
from languages import JAVA_HEADER
from porting import fn
from porting import port_java as port

NODE = """class Node {
    int value;
    Node next;

    Node(int value) {
        this.value = value;
    }
}
"""

GIVEN_APPEND_AND_TO_LIST = """    // append and toList are given - read them first
    public void append(int value) {
        Node node = new Node(value);
        if (head == null) {
            head = node;
            return;
        }
        Node current = head;
        while (current.next != null) {
            current = current.next;
        }
        current.next = node;
    }

    public List<Integer> toList() {
        List<Integer> values = new ArrayList<>();
        for (Node current = head; current != null; current = current.next) {
            values.add(current.value);
        }
        return values;
    }
"""


def linked_list_starter(methods):
    return (JAVA_HEADER + "\n" + NODE + "\nclass LinkedList {\n    Node head;\n\n"
            + methods.strip("\n") + "\n}\n")


def filled(values):
    """Setup code that appends values to a new LinkedList called ll."""
    return "LinkedList ll = new LinkedList();\nfor (int v : new int[]{" + ", ".join(map(str, values)) + "}) ll.append(v);"


TREE_NODE = """class TreeNode {
    int value;
    TreeNode left;
    TreeNode right;

    TreeNode(int value) {
        this.value = value;
    }

    TreeNode(int value, TreeNode left, TreeNode right) {
        this.value = value;
        this.left = left;
        this.right = right;
    }
}
"""

GIVEN_INSERT = """    // insert is given - read it first
    public void insert(int value) {
        if (root == null) {
            root = new TreeNode(value);
            return;
        }
        TreeNode node = root;
        while (true) {
            if (value == node.value) return;
            if (value < node.value) {
                if (node.left == null) { node.left = new TreeNode(value); return; }
                node = node.left;
            } else {
                if (node.right == null) { node.right = new TreeNode(value); return; }
                node = node.right;
            }
        }
    }
"""

GIVEN_IN_ORDER = """
    public List<Integer> inOrder() {
        List<Integer> result = new ArrayList<>();
        visit(root, result);
        return result;
    }

    private static void visit(TreeNode node, List<Integer> result) {
        if (node == null) return;
        visit(node.left, result);
        result.add(node.value);
        visit(node.right, result);
    }
"""


def bst_starter(methods, given=""):
    return (JAVA_HEADER + "\n" + TREE_NODE + "\nclass BST {\n    TreeNode root;\n\n"
            + given + methods.rstrip("\n") + "\n}\n")


def build(values):
    """Setup code that inserts values into a new BST called t."""
    return "BST t = new BST();\nfor (int v : new int[]{" + ", ".join(map(str, values)) + "}) t.insert(v);"


TREES = {
    "id": "java-dsa-trees",
    "title": "Binary Search Trees",
    "summary": "Trees of nodes with two child references, kept in order so that searching halves the work at every step.",
    "lesson": [
        {
            "heading": "Trees",
            "text": "A tree node has references to its children. The node at the top is the root, a node with no children is a leaf, and a node with everything below it is a subtree. In a binary tree each node has at most two children, `left` and `right`; a missing child is `null`. The given `TreeNode` has a second constructor that takes the children, so a small tree can be written in one expression.",
            "code": "//        5\n//       / \\\n//      3   8\nTreeNode root = new TreeNode(5, new TreeNode(3), new TreeNode(8));",
        },
        {
            "heading": "The search tree rule",
            "text": "In a binary search tree (BST), everything in a node's left subtree is smaller than the node and everything in its right subtree is bigger - the whole subtrees, not just the children. So at each node you know which side a value must be on, and searching throws half the tree away at every step, like binary search.",
            "code": "static boolean contains(TreeNode node, int value) {\n    while (node != null) {\n        if (value == node.value) return true;\n        node = value < node.value ? node.left : node.right;\n    }\n    return false;\n}",
        },
        {
            "heading": "Inserting",
            "text": "Search for the value; where the search reaches a missing child is where the new node goes. A value already in the tree is not inserted again.",
        },
        {
            "heading": "Recursion fits trees",
            "text": "A tree is made of smaller trees, so most tree methods are short recursions on a `TreeNode`: answer for `null`, otherwise combine the answers for the two subtrees. Visiting left, then the node, then right (in-order) gives a BST's values in sorted order. Write the recursion as a `private static` helper that takes a node, and call it on `root` from the public method.",
            "code": "private static int count(TreeNode node) {\n    if (node == null) return 0;\n    return count(node.left) + 1 + count(node.right);\n}",
        },
        {
            "heading": "Height and speed",
            "text": "The height is the number of nodes on the longest root-to-leaf path. Search and insert are O(height): about log n for a well-shaped tree, but n for a tree built from already sorted values, which is just a line. Java's `TreeMap` and `TreeSet` are balanced search trees (red-black trees) that reshape themselves to keep the height small.",
        },
        {
            "heading": "Removing a node",
            "text": "A leaf is cut off. A node with one child is replaced by that child. A node with two children takes the value of its in-order successor (the smallest value in its right subtree), and the successor is removed from the right subtree instead. A helper that returns the new root of a subtree makes the re-linking simple: `node.left = removeFrom(node.left, value);`. Java's garbage collector frees nodes that nothing refers to any more.",
        },
        {
            "heading": "Common mistakes",
            "text": "Reading `.left` or `.value` of `null` - a `NullPointerException`. Handle the empty tree first.\n\nValidating a BST by comparing each node only with its children. Every node must fit between bounds passed down from all its ancestors.",
        },
    ],
    "quiz": [
        {
            "question": "Insert 5, 3, 8, 1, 4 into an empty BST in that order. What are 3's children?",
            "answer": "`1` on the left and `4` on the right.",
        },
        {
            "question": "What does this produce for the tree from question 1?",
            "code": "static void visit(TreeNode node, List<Integer> out) {\n    if (node == null) return;\n    visit(node.left, out);\n    out.add(node.value);\n    visit(node.right, out);\n}",
            "answer": "`[1, 3, 4, 5, 8]` - in-order traversal of a BST is always sorted.",
        },
        {
            "question": "Is this a valid BST?",
            "code": "TreeNode root = new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(3), new TreeNode(7)));",
            "answer": "No: 3 is in 5's right subtree, so it would have to be bigger than 5. Each node is fine against its own children, which is why checking only children is not enough.",
        },
    ],
    "problems": [
        {
            "id": "bst-insert",
            "title": "Insert and Search",
            "difficulty": "easy",
            "description": "TreeNode is given. Complete the BST class: insert(value) adds a value in the right place (ignoring a value that is already there), and contains(value) returns true if the value is in the tree. Walk down one path using the BST rule - do not visit every node.",
            "starter": bst_starter("    public void insert(int value) {\n    }\n\n    public boolean contains(int value) {\n        return false;\n    }\n"),
            "compare": "exact",
            "tests": [
                {"setup": build([5, 3, 8]), "check": "new int[]{t.root.value, t.root.left.value, t.root.right.value}", "expected": [5, 3, 8]},
                {"setup": build([5, 3, 8, 1, 4]), "check": "new boolean[]{t.contains(4), t.contains(7)}", "expected": [True, False]},
                {"edge": "empty tree", "check": "new BST().contains(1)", "expected": False},
                {"setup": build([5, 3, 1]), "check": "t.root.left.left.value", "expected": 1},
                {"edge": "duplicate values", "setup": build([5, 5]), "check": "t.root.left == null && t.root.right == null", "expected": True},
                {"edge": "single node", "setup": build([7]), "check": "new boolean[]{t.contains(7), t.root.left == null}", "expected": [True, True]},
                {"edge": "sorted input makes a line", "setup": build([1, 2, 3, 4]), "check": "t.root.right.right.right.value", "expected": 4},
            ],
            "hints": [
                "Searching and inserting walk the same path: at each node the BST rule says go left or go right.",
                "contains: start at root and move to the left or right child until you find the value or reach null. insert: walk the same way until the child you need is null - put the new node there.",
                "An empty tree is special for insert: the new node becomes root. Stop when value == node.value, so duplicates are ignored. Create nodes with new TreeNode(value).",
                "Structure: contains: TreeNode node = root; while (node != null) { if equal return true; node = value < node.value ? node.left : node.right; } return false. insert: if (root == null) { root = new TreeNode(value); return; } loop: pick the side; if that child is null, create it and return; else move to it.",
            ],
            "questions": [
                "Why does contains only need one node per level?",
                "What shape does the tree take when the values arrive sorted?",
            ],
        },
        {
            "id": "bst-inorder",
            "title": "In-Order Traversal",
            "difficulty": "easy",
            "description": "insert is given. Add inOrder(), which returns all the values as a list in ascending order, and size(), which counts the nodes. Visit the nodes recursively - do not sort.",
            "starter": bst_starter("\n    public List<Integer> inOrder() {\n        return new ArrayList<>();\n    }\n\n    public int size() {\n        return 0;\n    }\n", GIVEN_INSERT),
            "compare": "exact",
            "tests": [
                {"setup": build([5, 3, 8, 1, 4]), "check": "t.inOrder()", "expected": [1, 3, 4, 5, 8]},
                {"setup": build([5, 3, 8, 1, 4]), "check": "t.size()", "expected": 5},
                {"edge": "empty tree", "check": "new BST().inOrder()", "expected": []},
                {"edge": "empty tree", "check": "new BST().size()", "expected": 0},
                {"edge": "duplicate values", "setup": build([2, 2, 1]), "check": "t.inOrder()", "expected": [1, 2]},
                {"edge": "negative numbers", "setup": build([0, -5, 5, -10]), "check": "t.inOrder()", "expected": [-10, -5, 0, 5]},
                {"edge": "single node", "setup": build([9]), "check": "new int[]{t.size(), t.inOrder().get(0)}", "expected": [1, 9]},
            ],
            "hints": [
                "Left subtree values are smaller and right subtree values are bigger. In which order should you visit the three parts to get sorted output?",
                "Left subtree, then the node, then the right subtree - and the same rule inside each subtree. That is a recursion on TreeNodes.",
                "Write private static helpers that take a TreeNode (and, for inOrder, the List<Integer> to add to). null is the base case.",
                "Structure: static void visit(TreeNode n, List<Integer> out) { if (n == null) return; visit(n.left, out); out.add(n.value); visit(n.right, out); } inOrder: List<Integer> out = new ArrayList<>(); visit(root, out); return out. static int count(TreeNode n) { return n == null ? 0 : count(n.left) + 1 + count(n.right); }",
            ],
            "questions": [
                "Why does in-order traversal of a BST come out sorted?",
                "Why can every call of the helper add to the same list?",
            ],
        },
        {
            "id": "bst-height",
            "title": "Height, Minimum and Maximum",
            "difficulty": "easy",
            "description": "insert is given. Add height() - the number of nodes on the longest path from the root down to a leaf, 0 for an empty tree - and minValue() and maxValue(), which return the smallest and largest values and throw a NoSuchElementException on an empty tree.",
            "starter": bst_starter("\n    public int height() {\n        return 0;\n    }\n\n    public int minValue() {\n        return 0;\n    }\n\n    public int maxValue() {\n        return 0;\n    }\n", GIVEN_INSERT),
            "compare": "exact",
            "tests": [
                {"setup": build([5, 3, 8, 1]), "check": "t.height()", "expected": 3},
                {"setup": build([5, 3, 8, 1]), "check": "new int[]{t.minValue(), t.maxValue()}", "expected": [1, 8]},
                {"edge": "empty tree", "check": "new BST().height()", "expected": 0},
                {"edge": "empty tree", "setup": "BST t = new BST();", "check": "t.minValue()", "raises": "NoSuchElementException"},
                {"edge": "single node", "setup": build([4]), "check": "new int[]{t.height(), t.minValue(), t.maxValue()}", "expected": [1, 4, 4]},
                {"edge": "sorted input makes a line", "setup": build([1, 2, 3, 4, 5]), "check": "t.height()", "expected": 5},
                {"setup": build([3, 1, 4, 2, 5]), "check": "t.height()", "expected": 3},
            ],
            "hints": [
                "Where is the smallest value in a BST? Smaller values are always to the left.",
                "min and max need no recursion: keep going left (or right) until there is no further child. Height does: a tree is one node taller than its taller subtree.",
                "height(null) is 0; otherwise 1 + Math.max(height of left, height of right). Throw a NoSuchElementException before walking an empty tree.",
                "Structure: static int h(TreeNode n) { return n == null ? 0 : 1 + Math.max(h(n.left), h(n.right)); } minValue: if (root == null) throw new NoSuchElementException(\"empty tree\"); TreeNode n = root; while (n.left != null) n = n.left; return n.value; maxValue mirrors it.",
            ],
            "questions": [
                "Why is a height of about log n the best possible for n nodes?",
                "Which Java collections keep their trees balanced for you?",
            ],
        },
        {
            "id": "valid-bst",
            "title": "Debug: Is It a BST?",
            "difficulty": "medium",
            "description": "isValidBst(node) should return true if the tree rooted at node is a valid binary search tree: every value in a node's left subtree is smaller than it and every value in its right subtree is bigger (no duplicates). The given version only compares each node with its own children - which looks right, but is not. Find the trees it gets wrong and fix it. You may add a helper method.",
            "starter": JAVA_HEADER + "\n" + TREE_NODE + """
class ValidBst {
    public static boolean isValidBst(TreeNode node) {
        if (node == null) return true;
        if (node.left != null && node.left.value >= node.value) return false;
        if (node.right != null && node.right.value <= node.value) return false;
        return isValidBst(node.left) && isValidBst(node.right);
    }
}
""",
            "compare": "exact",
            "tests": [
                {"check": "isValidBst(new TreeNode(5, new TreeNode(1), new TreeNode(6, new TreeNode(3), new TreeNode(7))))", "expected": False},
                {"check": "isValidBst(new TreeNode(10, new TreeNode(5, null, new TreeNode(15)), new TreeNode(20)))", "expected": False},
                {"check": "isValidBst(new TreeNode(2, new TreeNode(1), new TreeNode(3)))", "expected": True},
                {"edge": "empty tree", "check": "isValidBst(null)", "expected": True},
                {"edge": "single node", "check": "isValidBst(new TreeNode(1))", "expected": True},
                {"edge": "duplicate values", "check": "isValidBst(new TreeNode(2, new TreeNode(2), null))", "expected": False},
                {"check": "isValidBst(new TreeNode(5, new TreeNode(3, new TreeNode(1), new TreeNode(4)), new TreeNode(8)))", "expected": True},
            ],
            "hints": [
                "Draw the first test's tree. Every node is fine against its own children - so why is it not a BST?",
                "3 sits in the right subtree of 5, so it must be bigger than 5, not just smaller than its parent 6. A node has to respect every ancestor.",
                "Pass an allowed range down the recursion in a helper: going left, the node's value becomes the upper bound; going right, the lower bound. Integer (not int) bounds can be null, meaning 'no limit'.",
                "Structure: static boolean within(TreeNode n, Integer low, Integer high) { if (n == null) return true; if (low != null && n.value <= low) return false; if (high != null && n.value >= high) return false; return within(n.left, low, n.value) && within(n.right, n.value, high); } and isValidBst returns within(node, null, null).",
            ],
            "questions": [
                "Why did the valid trees pass even with the bug?",
                "Why are Integer bounds that can be null neater than using Integer.MIN_VALUE and MAX_VALUE?",
            ],
        },
        {
            "id": "bst-remove",
            "title": "Remove a Value",
            "difficulty": "medium",
            "description": "insert and inOrder are given. Add remove(value), which takes a value out of the tree and keeps it a valid BST. Removing a value that is not there does nothing. When the node has two children, replace its value with the smallest value in its right subtree and remove that value from the right subtree instead.",
            "starter": bst_starter("\n    public void remove(int value) {\n    }\n", GIVEN_INSERT + GIVEN_IN_ORDER),
            "compare": "exact",
            "tests": [
                {"setup": build([5, 3, 8, 1, 4, 7, 9]) + "\nt.remove(1);", "check": "t.inOrder()", "expected": [3, 4, 5, 7, 8, 9]},
                {"setup": build([5, 3, 8, 1, 4, 7, 9]) + "\nt.remove(5);", "check": "t.root.value", "expected": 7},
                {"setup": build([5, 3, 8, 1, 4, 7, 9]) + "\nt.remove(3);", "check": "t.inOrder()", "expected": [1, 4, 5, 7, 8, 9]},
                {"setup": build([5, 3, 8, 1, 4, 7, 9]) + "\nt.remove(5);", "check": "t.inOrder()", "expected": [1, 3, 4, 7, 8, 9]},
                {"edge": "node with one child", "setup": build([5, 3, 1]) + "\nt.remove(3);", "check": "new int[]{t.root.left.value, t.inOrder().size()}", "expected": [1, 2]},
                {"edge": "value not in the tree", "setup": build([5, 3, 8]) + "\nt.remove(42);", "check": "t.inOrder()", "expected": [3, 5, 8]},
                {"edge": "empty tree", "setup": "BST t = new BST();\nt.remove(1);", "check": "t.inOrder()", "expected": []},
                {"edge": "single node", "setup": build([7]) + "\nt.remove(7);", "check": "t.root == null", "expected": True},
            ],
            "hints": [
                "First find the node, as in contains. Then it depends on how many children it has: none, one, or two.",
                "No children: it disappears. One child: the child takes its place. Two children: keep the node, copy in the smallest value of its right subtree, and remove that value from the right subtree.",
                "A private static helper that returns the new root of a subtree makes re-linking easy: node.left = removeFrom(node.left, value). Returning null removes a leaf; returning the only child replaces a one-child node.",
                "Structure: static TreeNode removeFrom(TreeNode n, int value) { if (n == null) return null; if (value < n.value) n.left = removeFrom(n.left, value); else if (value > n.value) n.right = removeFrom(n.right, value); else { if (n.left == null) return n.right; if (n.right == null) return n.left; find the minimum m of n.right; n.value = m; n.right = removeFrom(n.right, m); } return n; } and remove sets root = removeFrom(root, value).",
            ],
            "questions": [
                "Why does the in-order successor have at most one child?",
                "What happens to a node once nothing refers to it any more?",
            ],
        },
    ],
}


TRACK = {
    "id": "java-dsa",
    "title": "Data Structures & Algorithms in Java",
    "description": "The classic structures and techniques, with Java's collections and references.",
    "milestones": [
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-hashing",
            "title": "Complexity, Arrays & Hashing",
            "summary": "Measure how fast a solution is, and use HashSet and HashMap to avoid repeated scanning.",
            "lesson": [
                {
                    "heading": "Correct is not enough",
                    "text": "From here on, most problems have an obvious solution that is too slow and a cleverer one that is fast. Big-O describes how the work grows with the input size n: O(1) stays the same, O(n) grows in step with n (one loop), O(n^2) is a loop inside a loop, O(log n) halves the problem each step.",
                },
                {
                    "heading": "Count the loops - including hidden ones",
                    "text": "One loop over the input is O(n); a nested loop is O(n^2). Library calls hide loops too: `list.contains(x)` and `list.indexOf(x)` scan the whole list, so calling them inside a loop is O(n^2).",
                    "code": "for (int a : nums) {                   // n times\n    if (list.contains(a + 1)) {          // up to n more each time\n        count++;\n    }\n}",
                },
                {
                    "heading": "Trading memory for speed",
                    "text": "`HashSet` and `HashMap` answer 'have I seen this?' and 'what did I store for this key?' in O(1) on average. Remembering what you have seen usually replaces an inner loop and turns O(n^2) into O(n), at the price of O(n) extra memory.",
                    "code": "Set<Integer> seen = new HashSet<>();\nfor (int n : nums) {\n    if (seen.contains(n)) {\n        // seen before - found in O(1)\n    }\n    seen.add(n);\n}",
                },
                {
                    "heading": "How to approach each problem",
                    "text": "1. Solve a small example by hand. 2. Describe the brute force solution and its complexity. 3. Ask what work is repeated, and what you could remember to avoid it.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `count` at the end, and what would it be if both loops ran to 200?",
                    "code": "int count = 0;\nfor (int a = 0; a < 100; a++) {\n    for (int b = 0; b < 100; b++) {\n        count++;\n    }\n}",
                    "answer": "`10000`, and `40000` for 200: doubling the input quadrupled the work - O(n^2).",
                },
                {
                    "question": "What is the time complexity?",
                    "code": "static boolean hasRepeat(List<Integer> nums) {\n    for (int i = 0; i < nums.size(); i++) {\n        if (nums.lastIndexOf(nums.get(i)) != i) return true;\n    }\n    return false;\n}",
                    "answer": "O(n^2): lastIndexOf scans the whole list for every i - a hidden inner loop.",
                },
            ],
            "problems": [
                port(
                    "has-pair-sum",
                    signature=fn("has_pair_sum", "bool", nums="array[int]", target="int"),
                    description="Return true if two numbers at different positions in nums add up to target, and false otherwise. First think of the brute-force solution and its complexity - then aim for O(n).",
                    hints=[
                        "Brute force tries every pair with a loop inside a loop: O(n^2). What is the repeated work?",
                        "For each number n, the question is 'have I already seen target - n?'. A HashSet answers that in O(1).",
                        "Check for the partner before adding the current number, so a single 5 cannot pair with itself for target 10.",
                        "Structure: Set<Integer> seen = new HashSet<>(); for (int n : nums) { if (seen.contains(target - n)) return true; seen.add(n); } return false;",
                    ],
                    questions=[
                        "What are the time and space complexities of your solution?",
                        "Which test fails if you add the number before checking for its partner?",
                    ],
                ),
                port(
                    "two-sum",
                    signature=fn("two_sum", "array[int]", nums="array[int]", target="int"),
                    description="Given an array of integers nums and an integer target, return the indices of the two numbers that add up to target, as an int array of two. Each input has exactly one solution, and you may not use the same element twice. The order of the two indices does not matter.",
                    hints=[
                        "For each number, you know exactly which partner it needs: target - nums[i].",
                        "Pair With Sum only needed to know whether the partner was seen. Now you need where it was seen.",
                        "A HashMap<Integer, Integer> from value to index remembers both. Look the partner up before storing the current number.",
                        "Structure: Map<Integer, Integer> indexOf = new HashMap<>(); for (int i = 0; i < nums.length; i++) { int need = target - nums[i]; if (indexOf.containsKey(need)) return new int[]{indexOf.get(need), i}; indexOf.put(nums[i], i); } return new int[0];",
                    ],
                    questions=[
                        "What are the time and space complexities of the brute-force and the HashMap approach?",
                        "How does your solution behave when the array contains duplicate numbers?",
                    ],
                ),
                port(
                    "missing-number",
                    signature=fn("missing_number", "int", nums="array[int]"),
                    description="nums contains n different numbers taken from the range 0 to n, so exactly one number of that range is missing. Return it.",
                    hints=[
                        "If nums has n numbers, the full range 0..n has n + 1 candidates, and one is absent.",
                        "Brute force asks 'is it there?' by scanning for each candidate. What makes that question O(1)?",
                        "Put the numbers in a HashSet and test the candidates 0..n. (Or use arithmetic: the sum of 0..n minus the sum of nums.)",
                        "Structure: Set<Integer> present = new HashSet<>(); add every number; for (int c = 0; c <= nums.length; c++) if (!present.contains(c)) return c; return -1;",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-two-pointers",
            "title": "Two Pointers",
            "summary": "Walk through data with two indexes instead of a nested loop.",
            "lesson": [
                {
                    "heading": "The idea",
                    "text": "A 'pointer' here is just an index variable. Many problems that seem to need a loop inside a loop can be solved with two indexes that only move forward (or towards each other), which is O(n).",
                },
                {
                    "heading": "One index per sequence",
                    "text": "With two sequences, keep a position in each. Compare the two current items, act, and advance one index (or both). When the loop ends because one sequence ran out, deal with what is left of the other.",
                    "code": "int i = 0, j = 0;\nwhile (i < a.length && j < b.length) {\n    // compare a[i] and b[j], then move i or j\n}",
                },
                {
                    "heading": "From both ends",
                    "text": "On one sequence, start one index at each end and move them towards each other until they meet. For an empty array, right starts at -1, so the loop simply does not run.",
                    "code": "int left = 0;\nint right = nums.length - 1;\nwhile (left < right) {\n    // ...\n    left++;\n    right--;\n}",
                },
            ],
            "quiz": [
                {
                    "question": "What is `steps` at the end?",
                    "code": "int[] nums = {1, 3, 4, 6};\nint left = 0, right = 3;\nList<Integer> steps = new ArrayList<>();\nwhile (left < right) {\n    int total = nums[left] + nums[right];\n    steps.add(total);\n    if (total == 9) break;\n    if (total < 9) left++; else right--;\n}",
                    "answer": "`[7, 9]`. 1 + 6 is too small, so left moves to 3; 3 + 6 is 9.",
                },
                {
                    "question": "Merging {1, 5} and {2, 3, 4}: which items are still unplaced when the main loop ends?",
                    "answer": "Just `5`. The second array ran out after 4, so the rest of the first must be added after the loop.",
                },
            ],
            "problems": [
                port(
                    "pair-sum-sorted",
                    signature=fn("pair_sum_sorted", "bool", nums="array[int]", target="int"),
                    description="nums is sorted in ascending order. Return true if two numbers at different positions add up to target. Use two pointers - no set or map - for O(n) time and O(1) extra memory.",
                    hints=[
                        "Start with the smallest and the largest number. If their sum is too small, which one can never be part of an answer?",
                        "Put one index at each end and let the sorted order tell you which to move after each comparison.",
                        "Sum too small: move left forward. Too big: move right back. When they meet, there is no pair.",
                        "Structure: int left = 0, right = nums.length - 1; while (left < right) { int s = nums[left] + nums[right]; if (s == target) return true; if (s < target) left++; else right--; } return false;",
                    ],
                    questions=[
                        "Why is it safe to discard the smallest number when the sum is too small?",
                        "Why does this need a sorted array, when Pair With Sum did not?",
                    ],
                ),
                port(
                    "merge-sorted-lists",
                    signature=fn("merge_sorted", "list[int]", a="array[int]", b="array[int]"),
                    description="a and b are each sorted in ascending order. Return one list containing all their numbers in ascending order. Do not just combine and sort - merge them in one pass.",
                    hints=[
                        "The smallest number overall is either a[0] or b[0]. After you take it, the same question repeats.",
                        "Keep an index into each array, and always take the smaller of the two current numbers.",
                        "When one array runs out, everything left in the other is already sorted and bigger - copy it over.",
                        "Structure: List<Integer> result = new ArrayList<>(); int i = 0, j = 0; while (i < a.length && j < b.length) add the smaller of a[i] and b[j] and advance that index; then add the rest of a, then the rest of b; return result;",
                    ],
                    questions=[
                        "What is the time complexity in terms of the two lengths?",
                        "Why is this better than putting both into one list and sorting it?",
                    ],
                ),
                port(
                    "is-subsequence",
                    signature=fn("is_subsequence", "bool", s="str", t="str"),
                    description="Return true if s is a subsequence of t: you can get s by deleting zero or more characters of t without changing the order of the rest.",
                    hints=[
                        "Read t from left to right while keeping a finger on the next character of s you still need.",
                        "One index into s, one into t. The t index always moves; when does the s index move?",
                        "Advance the s index only when the two current characters match. If it reaches the end of s, all of s was found in order.",
                        "Structure: int i = 0, j = 0; while (i < s.length() && j < t.length()) { if (s.charAt(i) == t.charAt(j)) i++; j++; } return i == s.length();",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-stack",
            "title": "Stacks in Action",
            "summary": "Use ArrayDeque as a stack to match, cancel and evaluate.",
            "lesson": [
                {
                    "heading": "ArrayDeque as a stack",
                    "text": "`Deque<Character> stack = new ArrayDeque<>();` gives you `push`, `peek` (look at the top), `pop` (remove and return the top) and `isEmpty`. `pop` on an empty ArrayDeque throws a `NoSuchElementException`, and `peek` returns null, so check `isEmpty()` first. (Java also has an old `Stack` class; ArrayDeque is the modern choice.)",
                    "code": "Deque<Character> stack = new ArrayDeque<>();\nstack.push('(');\nchar open = stack.peek();   // '('\nstack.pop();\nboolean done = stack.isEmpty();   // true",
                },
                {
                    "heading": "The usual shape",
                    "text": "Loop over the input once. For each item, either push it for later or pop earlier items and combine them with it. Each item is pushed and popped at most once: O(n).",
                },
                {
                    "heading": "Strings to numbers",
                    "text": "`Integer.parseInt(token)` turns text like \"-3\" into an int. To tell an operator from a number, compare the whole token with equals: `token.equals(\"+\")` - never `==`.",
                },
            ],
            "quiz": [
                {
                    "question": "What is left in the StringBuilder at the end?",
                    "code": "StringBuilder st = new StringBuilder();\nfor (char ch : \"abba\".toCharArray()) {\n    int n = st.length();\n    if (n > 0 && st.charAt(n - 1) == ch) st.deleteCharAt(n - 1);\n    else st.append(ch);\n}",
                    "answer": "Nothing. a is pushed, b is pushed, the second b cancels the first, and the last a cancels the first a. (A StringBuilder works as a stack of chars.)",
                },
                {
                    "question": "Checking \"([)]\": what is on the stack when the first closing bracket arrives, and what is the answer?",
                    "answer": "`(` and `[` with `[` on top. The closer is `)`, which does not match `[`, so the answer is false.",
                },
            ],
            "problems": [
                port(
                    "valid-parentheses",
                    signature=fn("is_valid", "bool", s="str"),
                    description="s contains only the characters ( ) [ ] { }. Return true if every bracket is closed by the same kind of bracket, in the right order.",
                    hints=[
                        "The most recently opened bracket must be the first one closed.",
                        "Push every opening bracket. Each closing bracket must match the one on top, which you then pop.",
                        "A closer with an empty stack is invalid, and so is anything left open at the end. A small helper that maps ')' to '(' etc. keeps the comparison tidy.",
                        "Structure: Deque<Character> stack = new ArrayDeque<>(); for (char c : s.toCharArray()) { if c is an opener, push it; else { if (stack.isEmpty() || stack.pop() != openerFor(c)) return false; } } return stack.isEmpty();",
                    ],
                ),
                port(
                    "remove-adjacent-duplicates",
                    signature=fn("remove_adjacent_duplicates", "str", s="str"),
                    hints=[
                        "Removing one pair can make two new letters neighbours. One pass works if you keep the right thing around.",
                        "Keep the surviving letters on a stack. A new letter only needs comparing with the most recent survivor.",
                        "A StringBuilder works as the stack: append to push, charAt(length() - 1) to look, deleteCharAt(length() - 1) to pop.",
                        "Structure: StringBuilder st = new StringBuilder(); for (char c : s.toCharArray()) { int n = st.length(); if (n > 0 && st.charAt(n - 1) == c) st.deleteCharAt(n - 1); else st.append(c); } return st.toString();",
                    ],
                ),
                port(
                    "evaluate-rpn",
                    signature=fn("evaluate_rpn", "int", tokens="array[str]"),
                    description="tokens is an array of strings forming an expression in Reverse Polish Notation, where each operator comes after its two operands: {\"2\", \"1\", \"+\"} means 2 + 1. Each token is a whole number or one of \"+\", \"-\", \"*\". Return the value. For \"-\", the operand that appeared first is subtracted from.",
                    hints=[
                        "Work through {\"2\", \"1\", \"+\", \"3\", \"*\"} by hand. Which numbers does each operator apply to?",
                        "An operator applies to the two most recent unused values, and its result becomes a value itself: a stack.",
                        "Push Integer.parseInt(token) for numbers. For an operator pop twice - the first pop is the right operand, the second the left - and push the result. Compare tokens with equals.",
                        "Structure: Deque<Integer> stack = new ArrayDeque<>(); for each token: if it is \"+\", \"-\" or \"*\": int right = stack.pop(); int left = stack.pop(); push the result; else push Integer.parseInt(token). Return stack.pop();",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-binary-search",
            "title": "Binary Search",
            "summary": "Find things in sorted data by halving - and avoid integer overflow while you do.",
            "lesson": [
                {
                    "heading": "Halving",
                    "text": "On sorted data, look at the middle element and discard the half that cannot contain the answer. A million items need about 20 steps: O(log n).",
                    "code": "int left = 0, right = nums.length - 1;\nwhile (left <= right) {\n    int mid = left + (right - left) / 2;\n    if (nums[mid] == target) return mid;\n    if (nums[mid] < target) left = mid + 1;\n    else right = mid - 1;\n}",
                },
                {
                    "heading": "Overflow",
                    "text": "`(left + right) / 2` can overflow when left and right are both large, because their sum no longer fits in an int - Java's own library had this bug for years. `left + (right - left) / 2` gives the same middle without the large sum. The same danger appears whenever you square a number: `mid * mid` needs `long` long before mid itself is big.",
                },
                {
                    "heading": "Boundaries, not just matches",
                    "text": "The same halving answers 'where is the first element that is at least x?' or 'what is the largest r with r * r <= n?'. Keep a best-so-far answer and keep narrowing until the range is empty.",
                },
                {
                    "heading": "The standard library",
                    "text": "`Arrays.binarySearch` exists - write your own here so you understand it.",
                },
            ],
            "quiz": [
                {
                    "question": "Searching for 9 in {1, 3, 5, 7, 9, 11}: which indexes does binary search look at?",
                    "answer": "2, then 4. left = 0, right = 5, mid = 2 (5 is too small, left = 3); mid = 3 + (5 - 3) / 2 = 4, which holds 9.",
                },
                {
                    "question": "What is wrong with this line when mid is 50000?",
                    "code": "int mid = 50000;\nint square = mid * mid;",
                    "answer": "50000 * 50000 = 2.5 billion, which does not fit in an int (the maximum is about 2.1 billion). The result overflows to a negative number. Use `long square = (long) mid * mid;`.",
                },
            ],
            "problems": [
                port(
                    "binary-search",
                    signature=fn("binary_search", "int", nums="array[int]", target="int"),
                    description="nums is sorted in ascending order with no duplicates. Return the index of target, or -1 if it is not there. Your solution must be O(log n).",
                    hints=[
                        "Look at the middle element. If it is not the target, which half can you throw away?",
                        "Keep left and right indexes for the part that might still hold the target, and narrow them.",
                        "mid = left + (right - left) / 2. Move left to mid + 1 or right to mid - 1 - never to mid itself, or the range can stop shrinking.",
                        "Structure: int left = 0, right = nums.length - 1; while (left <= right) { compute mid; if equal return mid; if smaller left = mid + 1; else right = mid - 1; } return -1;",
                    ],
                    questions=[
                        "Why must the array be sorted for this to work?",
                        "How many steps does an array of one million elements need at most?",
                    ],
                ),
                port(
                    "sqrt-floor",
                    signature=fn("sqrt_floor", "long", n="long"),
                    description="Return the largest whole number r with r * r <= n, for a whole number n of 0 or more. Use binary search over the possible answers - not Math.sqrt() or a loop that tries every number. Watch out: r * r can overflow an int.",
                    hints=[
                        "The possible answers 0..n are sorted, and for each you can ask 'is r * r too big?'. That is enough for binary search.",
                        "Search 0..n. If mid * mid <= n, mid could be the answer: remember it and search right. Otherwise search left.",
                        "Everything here is long, so mid * mid does not overflow for the test values. (In general, compare mid <= n / mid to avoid even that.)",
                        "Structure: long left = 0, right = n, answer = 0; while (left <= right) { long mid = left + (right - left) / 2; if (mid * mid <= n) { answer = mid; left = mid + 1; } else right = mid - 1; } return answer;",
                    ],
                ),
                port(
                    "first-at-least",
                    signature=fn("first_at_least", "int", nums="array[int]", target="int"),
                    description="nums is sorted in ascending order and may contain repeated values. Return the index of the first element that is greater than or equal to target, or nums.length if every element is smaller. Aim for O(log n).",
                    hints=[
                        "All the 'too small' elements come before all the 'big enough' ones. You are looking for the boundary.",
                        "Do not stop when you see the target - an equal element further left might exist. Keep narrowing.",
                        "If nums[mid] >= target, mid might be the answer: remember it and search left. Otherwise search right.",
                        "Structure: int left = 0, right = nums.length - 1, answer = nums.length; while (left <= right) { mid; if (nums[mid] >= target) { answer = mid; right = mid - 1; } else left = mid + 1; } return answer;",
                    ],
                    questions=[
                        "Why is nums.length the right starting value for the answer?",
                        "How would you find the last element that is at most target instead?",
                    ],
                ),
            ],
        },
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-linked-lists",
            "title": "Linked Lists & References",
            "summary": "Build a list from nodes connected by references, and rewire it.",
            "lesson": [
                {
                    "heading": "References",
                    "text": "A variable of a class type holds a reference to an object - the way to reach it. `new Node(5)` creates a Node and gives you a reference to it. `null` is the reference to nothing. Two variables can refer to the same node, and changing the node through one is visible through the other.",
                    "code": "Node first = new Node(1);\nfirst.next = new Node(2);\nint second = first.next.value;          // 2\nboolean end = first.next.next == null;  // true",
                },
                {
                    "heading": "Nodes and links",
                    "text": "Each node holds a value and a reference to the next node. The list itself only remembers the first node, `head`. The last node's `next` is `null`.",
                    "code": "class Node {\n    int value;\n    Node next;\n\n    Node(int value) {\n        this.value = value;\n    }\n}\n// head -> [1] -> [2] -> [3] -> null",
                },
                {
                    "heading": "Walking the list",
                    "text": "Start at head and follow next until you reach null.",
                    "code": "for (Node current = head; current != null; current = current.next) {\n    // current.value\n}",
                },
                {
                    "heading": "NullPointerException",
                    "text": "Reading `.value` or `.next` of `null` throws a `NullPointerException`. Most linked list bugs are exactly this: handle the empty list (head == null) before anything else, and save `current.next` before you change it, or the rest of the list is lost.",
                },
                {
                    "heading": "Memory",
                    "text": "Unlike C++, Java frees memory for you: once nothing refers to a node any more, the garbage collector reclaims it. Unlinking a node is all it takes to remove it.",
                },
            ],
            "quiz": [
                {
                    "question": "What is `a.next.next.value`?",
                    "code": "Node a = new Node(1);\na.next = new Node(2);\na.next.next = new Node(3);",
                    "answer": "`3`.",
                },
                {
                    "question": "What is wrong with this walk?",
                    "code": "Node current = head;\nwhile (current.next != null) {\n    values.add(current.value);\n    current = current.next;\n}",
                    "answer": "It skips the last node's value, and on an empty list `head.next` throws a NullPointerException because head is null. Loop `while (current != null)`.",
                },
            ],
            "problems": [
                port(
                    "linked-list-search",
                    description="append and toList are written for you. Add two methods that walk the nodes: contains(value) returns true if any node holds value, and last() returns the value of the last node - throwing a NoSuchElementException if the list is empty. Walk the nodes - do not call toList.",
                    starter=linked_list_starter(GIVEN_APPEND_AND_TO_LIST + """
    public boolean contains(int value) {
        return false;
    }

    public int last() {
        return 0;
    }
"""),
                    tests=[
                        {"setup": filled([4, 8, 15]), "check": "new boolean[]{ll.contains(8), ll.contains(5)}", "expected": [True, False]},
                        {"setup": filled([4, 8, 15]), "check": "ll.last()", "expected": 15},
                        {"edge": "empty list", "check": "new LinkedList().contains(1)", "expected": False},
                        {"edge": "empty list", "setup": "LinkedList ll = new LinkedList();", "check": "ll.last()", "raises": "NoSuchElementException"},
                        {"edge": "single node", "setup": filled([7]), "check": "new Object[]{ll.contains(7), ll.last()}", "expected": [True, 7]},
                        {"setup": filled([1, 2, 3]), "check": "ll.contains(3)", "expected": True},
                    ],
                    hints=[
                        "Both methods are the walk from the lesson. toList in the starter shows it working.",
                        "contains is a search: return true the moment a node holds the value, false when the walk ends. last must stop on the final node instead of walking past it.",
                        "The final node is the one whose next is null (append finds it the same way). Check head == null first, because null has no .next.",
                        "Structure: contains: for (Node c = head; c != null; c = c.next) if (c.value == value) return true; return false. last: if (head == null) throw new NoSuchElementException(\"empty list\"); Node c = head; while (c.next != null) c = c.next; return c.value;",
                    ],
                    questions=[
                        "Why do the two walks use different loop conditions?",
                        "What happens if last() forgets the empty-list check?",
                    ],
                ),
                port(
                    "linked-list-basics",
                    description="Complete the LinkedList class (Node is given). append(value) adds a node at the end, prepend(value) adds one at the front, toList() returns the values from head to tail, and size() counts the nodes. Store the values in Node objects linked by next - not in an ArrayList.",
                    starter=linked_list_starter("""
    public void append(int value) {
    }

    public void prepend(int value) {
    }

    public List<Integer> toList() {
        return new ArrayList<>();
    }

    public int size() {
        return 0;
    }
"""),
                    tests=[
                        {"setup": "LinkedList ll = new LinkedList();\nll.append(1);\nll.append(2);\nll.append(3);", "check": "ll.toList()", "expected": [1, 2, 3]},
                        {"setup": "LinkedList ll = new LinkedList();\nll.prepend(1);\nll.prepend(2);", "check": "ll.toList()", "expected": [2, 1]},
                        {"edge": "empty list", "check": "new LinkedList().toList()", "expected": []},
                        {"edge": "empty list", "check": "new LinkedList().size()", "expected": 0},
                        {"setup": "LinkedList ll = new LinkedList();\nll.append(2);\nll.prepend(1);\nll.append(3);", "check": "ll.toList()", "expected": [1, 2, 3]},
                        {"setup": "LinkedList ll = new LinkedList();\nll.append(5);\nll.append(6);\nll.prepend(7);", "check": "ll.size()", "expected": 3},
                        {"edge": "links between nodes", "setup": "LinkedList ll = new LinkedList();\nll.append(5);\nll.prepend(4);", "check": "new Object[]{ll.head.value, ll.head.next.value, ll.head.next.next == null}", "expected": [4, 5, True]},
                    ],
                    hints=[
                        "toList and size are the same walk doing different work. prepend needs no walk. append walks to the last node.",
                        "prepend: the new node's next is the current head, then the new node becomes head. append: walk to the node whose next is null and hang the new node there.",
                        "An empty list has no last node: in append, if head is null, the new node simply becomes head.",
                        "Structure: append: Node node = new Node(value); if (head == null) { head = node; return; } walk while current.next != null; current.next = node. prepend: Node node = new Node(value); node.next = head; head = node. toList/size: walk from head.",
                    ],
                    questions=[
                        "Why is prepend O(1) but append O(n)?",
                        "How could the list make append O(1) too?",
                    ],
                ),
                port(
                    "reverse-linked-list",
                    description="Add a reverse() method that reverses the list in place by changing where the nodes' next references point. Afterwards head must be the node that used to be last. Do not create new nodes and do not copy the values into a list.",
                    starter=linked_list_starter(GIVEN_APPEND_AND_TO_LIST + """
    public void reverse() {
    }
"""),
                    tests=[
                        {"setup": filled([1, 2, 3]) + "\nll.reverse();", "check": "ll.toList()", "expected": [3, 2, 1]},
                        {"setup": filled([1, 2]) + "\nll.reverse();", "check": "ll.toList()", "expected": [2, 1]},
                        {"edge": "empty list", "setup": "LinkedList ll = new LinkedList();\nll.reverse();", "check": "ll.toList()", "expected": []},
                        {"edge": "single node", "setup": filled([7]) + "\nll.reverse();", "check": "ll.toList()", "expected": [7]},
                        {"setup": filled([1, 2, 3]) + "\nll.reverse();", "check": "ll.head.value", "expected": 3},
                        {"edge": "list still usable after reversing", "setup": filled([1, 2, 3]) + "\nll.reverse();\nll.append(0);", "check": "ll.toList()", "expected": [3, 2, 1, 0]},
                        {"setup": filled([1, 2, 3, 4]) + "\nll.reverse();\nll.reverse();", "check": "ll.toList()", "expected": [1, 2, 3, 4]},
                    ],
                    hints=[
                        "Draw 1 -> 2 -> 3 -> null and 3 -> 2 -> 1 -> null. The nodes stay put; every arrow turns around.",
                        "Walk the list once and point each node's next at the node behind it. You must remember the node behind you.",
                        "Changing current.next loses the way forward, so save it first. Three references: previous, current, and the saved next.",
                        "Structure: Node previous = null; Node current = head; while (current != null) { Node following = current.next; current.next = previous; previous = current; current = following; } head = previous;",
                    ],
                    questions=[
                        "Why does the old head end up pointing at null without any special case?",
                        "How much extra memory does your reverse use?",
                    ],
                ),
            ],
        },
        TREES,
        # ------------------------------------------------------------------
        {
            "id": "java-dsa-dynamic-programming",
            "title": "From Recursion to Dynamic Programming",
            "summary": "Solve each subproblem once, build answers bottom-up, and keep the numbers in range.",
            "lesson": [
                {
                    "heading": "Overlapping subproblems",
                    "text": "A naive recursive Fibonacci recomputes the same values over and over; fib(40) makes hundreds of millions of calls. Dynamic programming solves each subproblem once and reuses the answer.",
                    "code": "static long fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);    // exponential\n}",
                },
                {
                    "heading": "Bottom-up",
                    "text": "Start from the smallest cases and build upwards, so every answer you need is already known. If each answer needs only the previous one or two, two variables are enough.",
                    "code": "static long fib(int n) {\n    if (n < 2) return n;\n    long previous = 0, current = 1;\n    for (int i = 2; i <= n; i++) {\n        long next = previous + current;\n        previous = current;\n        current = next;\n    }\n    return current;\n}",
                },
                {
                    "heading": "Mind the size of the numbers",
                    "text": "These answers grow fast. fib(47) no longer fits in an int, and fib(93) not even in a long. Use `long` for the answer, and know where its limit is. (For bigger numbers Java has `BigInteger`.)",
                },
            ],
            "quiz": [
                {
                    "question": "What are `a` and `b` after the loop?",
                    "code": "long a = 1, b = 2;\nfor (int i = 0; i < 3; i++) {\n    long next = a + b;\n    a = b;\n    b = next;\n}",
                    "answer": "`a` is `5` and `b` is `8`: (1, 2) -> (2, 3) -> (3, 5) -> (5, 8).",
                },
                {
                    "question": "With the naive recursive fib, how many times is fib(2) computed while computing fib(5)?",
                    "answer": "`3` times - once inside fib(4) directly and once inside each of the two fib(3) calls.",
                },
            ],
            "problems": [
                port(
                    "fibonacci",
                    signature=fn("fib", "long", n="int"),
                    description="Return the n-th Fibonacci number: fib(0) is 0, fib(1) is 1, and each later one is the sum of the two before it. The tests go up to n = 70, so the naive recursion is far too slow - build the answer bottom-up, in a long.",
                    hints=[
                        "Try the naive recursion and watch the n = 70 test time out. Why is it so slow?",
                        "Build upwards from fib(0) and fib(1) so each value is computed once.",
                        "Only the previous two values are needed, so two long variables are enough. fib(70) does not fit in an int.",
                        "Structure: if (n < 2) return n; long previous = 0, current = 1; repeat n - 1 times: next = previous + current; previous = current; current = next; return current;",
                    ],
                    questions=[
                        "How many additions does your version make for fib(70)?",
                        "Which n is the first whose answer does not fit in a long?",
                    ],
                ),
                port(
                    "climbing-stairs",
                    signature=fn("climb_stairs", "long", n="int"),
                    hints=[
                        "To reach step n, your last move came from step n - 1 or from step n - 2.",
                        "So the number of ways to reach n is ways(n - 1) + ways(n - 2) - but computing that recursively repeats work.",
                        "Build it bottom-up like Fibonacci: ways(1) = 1, ways(2) = 2, and each later value is the sum of the two before.",
                        "Structure: if (n <= 2) return n; long prev = 1, cur = 2; for (int i = 3; i <= n; i++) { long next = prev + cur; prev = cur; cur = next; } return cur;",
                    ],
                    questions=[
                        "Why is this the Fibonacci sequence in disguise?",
                        "How would the answer change if you could also take three steps at once?",
                    ],
                ),
                port(
                    "max-subarray",
                    signature=fn("max_subarray", "int", nums="array[int]"),
                    description="Return the largest sum of a non-empty run of consecutive numbers in nums.",
                    hints=[
                        "Trying every start and end is O(n^2) or worse. Think about the best run that ends exactly at position i.",
                        "The best run ending at i either extends the best run ending at i - 1, or starts fresh at nums[i] - whichever is bigger.",
                        "Track that 'best ending here' and, separately, the best seen anywhere. Start both at nums[0], since the answer is at least one element.",
                        "Structure: int here = nums[0], best = nums[0]; for (int i = 1; i < nums.length; i++) { here = Math.max(nums[i], here + nums[i]); best = Math.max(best, here); } return best;",
                    ],
                ),
            ],
        },
    ],
}
