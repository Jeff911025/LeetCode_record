# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def accumulate(current_sum,node:TreeNode | None):
            if node is None:
                return 0
            if (node.left is None) and (node.right is None):
                return current_sum*10+node.val
            
            return accumulate(current_sum*10+node.val,node.left)+accumulate(current_sum*10+node.val,node.right)
        
        return accumulate(0,root)