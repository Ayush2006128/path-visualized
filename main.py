import pygame
from ui.ui_constants import WIDTH
from logic.algorithms.astar import AStar
from logic.algorithms.dijkstra import Dijkstra
from ui.frontend import make_grid, draw, WIN

def main(win, width):
    ROWS = 40
    grid = make_grid(ROWS, width)
    start = None
    end = None
    run = True

    while run:
        draw(win, grid, ROWS, width)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # Left Mouse Click (Place Start, End, Walls)
            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                row, col = pos[0] // (width // ROWS), pos[1] // (width // ROWS)
                node = grid[row][col]
                if not start and node != end:
                    start = node
                    start.make_start()
                elif not end and node != start:
                    end = node
                    end.make_end()
                elif node != end and node != start:
                    node.make_barrier()

            # Right Mouse Click (Erase)
            elif pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                row, col = pos[0] // (width // ROWS), pos[1] // (width // ROWS)
                node = grid[row][col]
                node.reset()
                if node == start:
                    start = None
                if node == end:
                    end = None

            # Spacebar or D for Dijkstra, A for A*, C to Clear
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_d) and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    Dijkstra(grid, start, end).solve(lambda: draw(win, grid, ROWS, width))
                if event.key == pygame.K_a and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    AStar(grid, start, end).solve(lambda: draw(win, grid, ROWS, width))
                if event.key == pygame.K_c:
                    start = None
                    end = None
                    grid = make_grid(ROWS, width)

    pygame.quit()


if __name__ == "__main__":
    main(WIN, WIDTH)
