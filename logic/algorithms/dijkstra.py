import numpy as np
import pygame
from queue import PriorityQueue


class Dijkstra:
    def __init__(self, grid, start, end):
        self.grid = grid
        self.start = start
        self.end = end
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows else 0

        self.came_from = {}
        self.dist = np.full((self.rows, self.cols), np.inf, dtype=float)
        self.start_row, self.start_col = start.get_pos()
        self.dist[self.start_row, self.start_col] = 0.0

    def reconstruct_path(self, current, draw):
        while current in self.came_from:
            current = self.came_from[current]
            current.make_path()
            draw()

    def solve(self, draw):
        count = 0
        open_set = PriorityQueue()
        open_set.put((0, count, self.start))
        visited = np.zeros((self.rows, self.cols), dtype=bool)
        open_set_hash = {self.start}

        while not open_set.empty():
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            current = open_set.get()[2]
            if visited[current.row, current.col]:
                continue

            visited[current.row, current.col] = True
            open_set_hash.discard(current)

            if current == self.end:
                self.reconstruct_path(self.end, draw)
                self.end.make_end()
                self.start.make_start()
                return True

            for neighbor in current.neighbors:
                row, col = neighbor.get_pos()
                temp_dist = self.dist[current.row, current.col] + 1.0

                if temp_dist < self.dist[row, col]:
                    self.came_from[neighbor] = current
                    self.dist[row, col] = temp_dist
                    count += 1
                    open_set.put((temp_dist, count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_open()

            draw()
            if current != self.start:
                current.make_closed()

        return False

