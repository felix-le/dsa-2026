Lesson page: https://felix-le.github.io/dsa-2026/dsa-binary-tree.html

# Binary Tree Basics — Inorder Traversal Guide

For LeetCode #94 Binary Tree Inorder Traversal. Method: DFS (Depth-First Search) — Inorder Traversal.

## 1. What a binary tree is

A binary tree (cây nhị phân) is made of nodes (nút) connected by arrows, like a linked list. The difference is the number of arrows:

- Linked list: each node has **1 arrow** (`next`). You walk in one straight line.
- Binary tree: each node has **2 arrows** (`left` and `right`). The path branches (rẽ nhánh) like a tree.

Words you need:

- **root** (gốc): the top node. The problem gives you `root`; you start there and walk down.
- **child** (con): a node below another node. Each node has at most 2 children: left child and right child.
- **parent** (cha/mẹ): the node above a child.
- **leaf** (lá): a node with no children (`left = None` and `right = None`).
- **subtree** (cây con): a node plus everything below it. Every child is the root of its own subtree.
- **null / None** (rỗng): there is no child on that side.

Example tree — root is 1, left child is 2, right child is 3:

```
    1
   / \
  2   3
```

Nodes 2 and 3 are leaves. Node 2 with everything below it (just itself here) is the left subtree of 1.

## 2. TreeNode in Python

LeetCode gives you this class. You do not write it; you only use it:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # the number stored in this node
        self.left = left    # left child, or None
        self.right = right  # right child, or None
```

Compare with the linked list node from problem #21:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next    # ONE arrow
```

Building the example tree by hand:

```python
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
```

Reading values: `root.val` is 1, `root.left.val` is 2, `root.right.val` is 3, `root.left.left` is `None`.

How LeetCode writes a tree as a list, for example `[1, null, 2, 3]`: read level by level (theo từng tầng). Root is 1, its left child is `null`, its right child is 2, and 2's left child is 3:

```
1
 \
  2
 /
3
```

## 3. Traversal: visiting every node in an order

Traversal (duyệt cây) means visiting every node exactly once and collecting the values in some order. There are three classic orders. They differ only in **when you take the root's value**:

- **Preorder**: root → left → right
- **Inorder**: left → root → right
- **Postorder**: left → right → root

Same tree, three different answers:

```
    1
   / \
  2   3
```

| Order     | Rule              | Result    |
| --------- | ----------------- | --------- |
| Preorder  | root, left, right | [1, 2, 3] |
| Inorder   | left, root, right | [2, 1, 3] |
| Postorder | left, right, root | [2, 3, 1] |

Memory hook: the prefix tells you where the root goes. **Pre** = root first, **in** = root in the middle, **post** = root last. Left always comes before right.

Problem #94 asks for **inorder**: left subtree first, then the root value, then the right subtree.

## 4. How recursion walks the tree

Recursion (đệ quy) fits trees because a subtree is itself a smaller tree. The thinking pattern:

1. **Base case** (trường hợp dừng): if the node is `None`, there is nothing to visit. Return.
2. **Recursive case**: do the same job on the left subtree, take the root value, then do the same job on the right subtree. Trust that each smaller call does its part correctly.

Pseudocode for inorder:

```
function inorder(node):
    if node is None: return
    inorder(node.left)     # whole left subtree first
    visit(node.val)        # then the root
    inorder(node.right)    # then the whole right subtree
```

Hand-trace on `[1, null, 2, 3]`:

```
1
 \
  2
 /
3
```

- Start at 1. Left child is `None` → nothing. Visit **1**. Go right to 2.
- At 2: go left to 3 first.
- At 3: left `None`, visit **3**, right `None`. Done with 3.
- Back at 2: visit **2**. Right child is `None`. Done.

Result: `[1, 3, 2]`. This matches Example 1 of problem #94.

One more trace, bigger tree `[1, 2, 3, 4, 5, null, 8, null, null, 6, 7, 9]`:

```
        1
       / \
      2   3
     / \   \
    4   5   8
       / \ /
      6  7 9
```

Inorder (left → root → right) gives: `[4, 2, 6, 5, 7, 1, 3, 9, 8]`.

Check the left half by hand: subtree rooted at 2 → left subtree 4 gives `[4]`, visit 2, right subtree 5 gives `[6, 5, 7]`. Together: `[4, 2, 6, 5, 7]`. Then visit 1, then the right subtree gives `[3, 9, 8]`.

Complexity: every node is visited once, so time is O(n). The recursion stack can grow as deep as the tree height, so extra space is O(h), where h is the height (chiều cao) of the tree.

## 5. Keywords and next step

- **binary tree** (noun, cây nhị phân): a tree where each node has at most two children, left and right.
- **root** (noun, gốc): the top node of the tree.
- **child** (noun, con): a node directly below another node.
- **leaf** (noun, lá): a node with no children.
- **subtree** (noun, cây con): a node and all nodes below it.
- **traversal** (noun, duyệt): visiting every node in a defined order.
- **inorder** (adjective, thứ tự giữa): left subtree, then root, then right subtree.
- **recursive** (adjective, đệ quy): a function that calls itself on smaller input.
- **iteratively** (adverb, lặp): using a loop instead of recursion. Problem #94 mentions this as a follow-up; recursion first.

Next step: write the Python solution for #94 yourself from the pseudocode in section 4. You need a result list to collect values, and a helper function that walks the tree. Then submit on LeetCode.
