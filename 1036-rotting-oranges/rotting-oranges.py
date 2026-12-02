from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        hungry = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    hungry += 1
                elif grid[i][j] == 2:
                    q.append((i, j))
        
        friends = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        time = 0
        while q and hungry > 0:
            for _ in range(len(q)):
                x, y = q.popleft()
                for fx, fy in friends:
                    nx, ny = x + fx, y + fy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        q.append((nx, ny))
                        hungry -= 1
            time += 1
        if hungry > 0:
            return -1
        return time
        