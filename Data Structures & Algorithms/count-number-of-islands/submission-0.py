class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        sr = None
        sc = None

        height = len(grid)
        width = len(grid[0])

        should_break = False


        for row in range(height):
            for col in range(width):
                if grid[row][col] == '1':
                    sr, sc = row, col
                    grid[sr][sc] = '0'
                    should_break = True
                    break

            if should_break:
                break
        
        if sr == None or sc == None:
            return 0

        queue = deque([(sr, sc)])

        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()

                neighbors = (r+1, c), (r-1, c), (r, c+1), (r, c-1)

                for row, col in neighbors:
                    if (0 <= row < height and 0 <= col < width and grid[row][col] == '1'):
                        queue.append((row, col))
                        grid[row][col] = '0'
        

        return 1 + self.numIslands(grid)