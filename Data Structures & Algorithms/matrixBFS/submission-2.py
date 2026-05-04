class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        length = 0
        visited = set()
        
        queue = [(0, 0)]
        visited.add((0,0))

        while queue:
            for i in range(len(queue)):
                row, col = queue.pop(0)
                if row == ROWS - 1 and col == COLS - 1:
                    return length

                directions = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
                for dr, dc in directions:
                    if (
                        0 <= dr < ROWS and 0 <= dc < COLS # within bounds
                        and grid[dr][dc] == 0 # valid cell
                        and (dr, dc) not in visited
                    ):
                        queue.append((dr, dc))
                        visited.add((dr, dc))
                
            length += 1
        
        return -1
