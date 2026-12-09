#Definition for a binary tree node.
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        # oaky we will solve this question using revcusive apporch nadscanning
        def check_node(node):
            if node is None:
                return 0
            height_left = check_node(node.left)
            if height_left == -1:
                return -1
            height_right = check_node(node.right)
            if height_right == -1:
                return -1
            if abs(height_left - height_right) > 1:
                return -1
            return 1 + max(height_left, height_right)

        return check_node(root) != -1




