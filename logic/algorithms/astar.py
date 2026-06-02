import numpy as np
import pygame
from queue import PriorityQueue


def heuristic(p1, p2):
    return int(np.abs(np.array(p1) - np.array(p2)).sum())


class AStar:
    def __init__(self, grid, start, end):
        self.grid = grid
        self.start = start
        self.end = end
        self.rows = len(grid)
        self.cols = len(grid[0]) if self.rows else 0

        self.came_from = {}
        self.g_score = np.full((self.rows, self.cols), np.inf, dtype=float)
        self.f_score = np.full((self.rows, self.cols), np.inf, dtype=float)

        self.start_row, self.start_col = start.get_pos()
        self.end_row, self.end_col = end.get_pos()
        self.g_score[self.start_row, self.start_col] = 0.0
        self.f_score[self.start_row, self.start_col] = heuristic(
            (self.start_row, self.start_col), (self.end_row, self.end_col)
        )

    def reconstruct_path(self, current, draw):
        while current in self.came_from:
            current = self.came_from[current]
            current.make_path()
            draw()

    def solve(self, draw):
        count = 0
        open_set = PriorityQueue()
        open_set.put((0, count, self.start))
        open_set_hash = {self.start}

        while not open_set.empty():
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            current = open_set.get()[2]
            open_set_hash.remove(current)

            if current == self.end:
                self.reconstruct_path(self.end, draw)
                self.end.make_end()
                self.start.make_start()
                return True

            for neighbor in current.neighbors:
                row, col = neighbor.get_pos()
                temp_g_score = self.g_score[current.row, current.col] + 1.0

                if temp_g_score < self.g_score[row, col]:
                    self.came_from[neighbor] = current
                    self.g_score[row, col] = temp_g_score
                    self.f_score[row, col] = temp_g_score + heuristic(
                        (row, col), (self.end_row, self.end_col)
                    )

                    if neighbor not in open_set_hash:
                        count += 1
                        open_set.put((self.f_score[row, col], count, neighbor))
                        open_set_hash.add(neighbor)
                        neighbor.make_open()

            draw()
            if current != self.start:
                current.make_closed()

        return False
