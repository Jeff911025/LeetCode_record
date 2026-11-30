# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        return self.countNodes_double_BS(root)

    def countNodes_double_BS(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        depth = 0
        current = root
        while(current.left is not None):
            depth += 1
            current = current.left

        if depth == 0:
            return 1

        # 來找最底下層是到哪個Node
        left = 0
        right = 2**depth-1
        while left <= right:
            mid = (left + right) // 2
            node = root
            l, r = 0, 2**depth - 1
            for _ in range(depth):
                m = (l + r) // 2
                if mid <= m:
                    node = node.left
                    r = m
                else:
                    node = node.right
                    l = m + 1 
            if node is None:
                right = mid-1
            else:
                left = mid+1
        return 2**depth-1 + right + 1

    def countNodes_naive_traversal(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return self.countNodes_naive_traversal(root.left)+self.countNodes_naive_traversal(root.right)+1