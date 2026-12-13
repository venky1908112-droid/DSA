from collections import deque
class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        q = deque()
        for i in range(m):
            for j in range(n):
                if (i in (0, m -1) or j in (0, n -1)) and grid[i][j] == 1:
                    grid[i][j] = 0
                    q.append((i, j))
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        while q:
            x, y  = q.popleft()
            for dx , dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                    grid[nx][ny] = 0
                    q.append((nx, ny))
        count = 0
        for row in grid:
            for val in row:
                if val == 1:
                    count += 1
        return count
