# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.max_sum = -1001
    def maxPathSum(self, root: TreeNode | None, is_root: bool = True) -> int:
        if root is None:
            return 0
        root_val = root.val
        left_val = self.maxPathSum(root.left, False)
        right_val = self.maxPathSum(root.right, False)
        if root_val + left_val + right_val > self.max_sum:
            self.max_sum = root_val + left_val + right_val

        if is_root:
            return self.max_sum
        return max(0,root_val+right_val,root_val+left_val)