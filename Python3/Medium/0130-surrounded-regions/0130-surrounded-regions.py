from collections import deque
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        self.BFS(board)

    def BFS(self, board: list[list[str]]) -> list[list[str]]:
        h,w = len(board),len(board[0])
        queue = deque()
        for i in range(h):
            for j in (0, w - 1):
                if board[i][j] == 'O':
                    queue.append((i, j))
                    board[i][j] = '#'
        for j in range(w):
            for i in (0, h - 1):
                if board[i][j] == 'O':
                    queue.append((i, j))
                    board[i][j] = '#'
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        while queue:
            y,x = queue.popleft()
            for (dy,dx) in directions:
                if (
                    0 <= (y + dy) < h and
                    0 <= (x + dx) < w and
                    board[y + dy][x + dx] == 'O'
                ):
                    board[y + dy][x + dx] = '#'
                    queue.append((y + dy, x + dx))

        for i in range(h):
            for j in range(w):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == '#':
                    board[i][j] = 'O'


        
        
        