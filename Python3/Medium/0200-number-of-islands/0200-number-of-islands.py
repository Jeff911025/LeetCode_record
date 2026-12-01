class Solution:
    
    from collections import deque
    def delete_island(self,grid,x,y,h,w):
        deltas = [(1,0), (0,1), (-1,0), (0,-1)]
        q = deque([(x,y)])
        grid[y][x] = "0"
        while q:
            x,y = q.popleft()
            
            for dx, dy in deltas:
                candidate_x = x + dx
                candidate_y = y + dy
                if(0<=candidate_x<w and 0<= candidate_y<h and grid[candidate_y][candidate_x]=="1"):
                    grid[candidate_y][candidate_x] = "0"
                    q.append((candidate_x,candidate_y))
            
        
    def numIslands(self, grid: List[List[str]]) -> int:
        h, w = len(grid), len(grid[0])
        count = 0

        for y in range(h):
            for x in range(w):
                if grid[y][x] == "1":
                    count += 1
                    self.delete_island(grid,x,y,h,w)

        return count