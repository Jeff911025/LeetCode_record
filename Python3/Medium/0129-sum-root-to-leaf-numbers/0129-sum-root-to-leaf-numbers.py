from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        # return self.sumNumbers_DFS(root)
        return self.sumNumbers_BFS(root)

    def sumNumbers_DFS(self, root: TreeNode | None, current_sum: int = 0) -> int:
        """
        核心思路：利用預設參數 current_sum 將上方累積的數字一路往下傳遞（進位 *10 + val）。
        注意：必須確認「左右子樹皆為 None（葉子節點）」才結算回傳，避免單邊空節點重複計算。
        """
        if root is None:
            return 0
            
        new_sum = current_sum * 10 + root.val
        if root.left is None and root.right is None:
            return new_sum
            
        return self.sumNumbers_DFS(root.left, new_sum) + self.sumNumbers_DFS(root.right, new_sum)

    # 方法二：廣度優先搜尋（BFS 迭代版 - 預留未來練習區）
    # 時間複雜度: O(n) | 空間複雜度: O(w)（w 為樹的最大寬度）
    def sumNumbers_BFS(self, root: TreeNode | None) -> int:
        """
        核心思路：（待補）使用 collections.deque 存放 (node, current_sum) 逐層往下推進。
        """
        if root is None:
            return 0  
        d = deque()
        total_sum,current_sum = 0,0
        current_sum += root.val
        d.append((root, current_sum))
        while d:
            (node,current_sum) = d.popleft()
            if node.left is not None:
                d.append((node.left,current_sum*10+node.left.val))
            if node.right is not None:
                d.append((node.right,current_sum*10+node.right.val))
            if (node.right is None)and(node.left is None):
                total_sum += current_sum
        return total_sum


    