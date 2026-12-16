# Lesson page: https://felix-le.github.io/dsa-2026/dsa-dsa-dec-15-issymmetric.html
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        def is_mirror(a,b):
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            if a.val != b.val:
                return False
            return ((is_mirror(a.left, b.right)) and is_mirror(a.right, b.left))
        return is_mirror(root.left, root.right)