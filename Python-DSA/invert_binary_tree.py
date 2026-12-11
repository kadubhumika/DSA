# Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        def invert_operation(node: TreeNode | None) -> TreeNode | None:
            if node is None:
                return None
            node.left, node.right = node.right, node.left
            left_side = invert_operation(node.left)
            right_side = invert_operation(node.right)
            node.left = left_side
            node.right = right_side
            return node

        return invert_operation(root)

