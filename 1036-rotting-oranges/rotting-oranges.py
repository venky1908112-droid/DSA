from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        good_habit = 0
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    good_habit += 1
                if grid[i][j] == 2:
                    q.append((i, j))
        if good_habit == 0:
            return 0
        directions = [(0, 1),(1, 0),(-1,0),(0,-1)]
        time = 0
        while q and good_habit > 0:
            time += 1
            for _ in range(len(q)):
                x, y = q.popleft()
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                        good_habit -= 1
                        grid[nx][ny] = 2
                        q.append((nx, ny))
        return -1 if good_habit > 0 else time
            

        