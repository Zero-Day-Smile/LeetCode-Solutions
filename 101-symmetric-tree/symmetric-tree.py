# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def f(a, b):
            if not a or not b:
                return a is b

            return (a.val == b.val and
                    f(a.left, b.right) and
                    f(a.right, b.left))

        return f(root.left, root.right)
