# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        # return self.countNodes_double_BS(root)
        return self.countNodes_height_check(root)
        # return self.countNodes_naive_traversal(root)

    # 方法一：雙重二分搜尋法（Double Binary Search）
    # 時間複雜度: O(log² n) | 空間複雜度: O(1)
    def countNodes_double_BS(self, root: TreeNode | None) -> int:
        """
        核心思路：
        1. 一路往左探底算出樹的深度 depth，上方全滿層數直接套公式 (2^depth - 1)。
        2. 外層 BS：在最後一層門牌 [0, 2^depth - 1] 之間，找出最後一個有住人的門牌號。
        3. 內層 BS：拿外層猜的 mid 當 target，從 root 靠切一半導航走 depth 步確認該位置是否存在。
        """
        if root is None:
            return 0
        depth = 0
        current = root
        while(current.left is not None):
            depth += 1
            current = current.left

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
    
    # 方法二：左右邊界深度比較法（滿二元樹剪枝遞迴）
    # 時間複雜度: O(log² n) | 空間複雜度: O(log n)（遞迴堆疊深度）
    def countNodes_height_check(self, root: TreeNode | None) -> int:
        """
        核心思路：同時往「最左邊」與「最右邊」探底算高度。
        1. 若左高度 == 右高度：代表這棵子樹是全滿的「滿二元樹」，直接套公式 2^h - 1 秒殺（剪枝）。
        2. 若高度不同：代表最後一層有缺口，拆成左右子樹遞迴計算（其中一邊必定全滿，下一層就會秒殺）。
        """
        if root is None:
            return 0
            
        left_depth = 0
        curr = root
        while(curr):
            left_depth += 1
            curr = curr.left
        right_depth = 0
        curr = root
        while(curr):
            right_depth += 1
            curr = curr.right
        if left_depth == right_depth: return 2**left_depth-1
        return self.countNodes_height_check(root.left) + self.countNodes_height_check(root.right) + 1

        

    # 方法三：基礎深度優先遍歷（DFS Naive Traversal）
    # 時間複雜度: O(n) | 空間複雜度: O(log n)
    def countNodes_naive_traversal(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return self.countNodes_naive_traversal(root.left)+self.countNodes_naive_traversal(root.right)+1