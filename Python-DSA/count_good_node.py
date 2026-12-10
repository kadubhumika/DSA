# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # here rule is simple
        # if children node are greater thsn patrent node then it is good
        # else bad dont count them
        count = 0

        def check_valid_count(head, parent):
            nonlocal count
            if head is None:
                return
            if head.val >= parent:
                count += 1
                parent = head.val
            check_valid_count(head.left, parent)
            check_valid_count(head.right, parent)

        check_valid_count(root, root.val)
        return count











