import numpy as np
import pygame

from viewer.common import (
    CELL_PIXELS,
    FPS_CAP,
    GRID_COLS,
    GRID_ROWS,
    WINDOW_TITLE,
    grid_to_surface
)


def random_grid(rows: int, cols: int, rng: np.random.Generator) -> np.ndarray:
    return rng.integers(0, 2, size=(rows, cols), dtype=np.uint8)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((GRID_COLS * CELL_PIXELS, GRID_ROWS * CELL_PIXELS))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    rng = np.random.default_rng()
    grid = random_grid(GRID_ROWS, GRID_COLS, rng)
    print(f"live cells: {int(grid.sum())} of {grid.size}")
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.blit(grid_to_surface(grid), (0, 0))
        pygame.display.flip()
        clock.tick(FPS_CAP)
    pygame.quit()


if __name__ == "__main__":
    main()