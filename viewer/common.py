import numpy as np
import pygame

GRID_ROWS = 100
GRID_COLS = 150
CELL_PIXELS = 6
FPS_CAP = 30
WINDOW_TITLE = "Life and Lenia"
GRAY_MAX = 255


def grid_to_surface(grid: np.ndarray) -> pygame.Surface:
    gray = (grid * GRAY_MAX).astype(np.uint8)
    rgb = np.stack([gray, gray, gray], axis=-1)
    small = pygame.surfarray.make_surface(rgb.swapaxes(0, 1))
    size = (grid.shape[1] * CELL_PIXELS, grid.shape[0] * CELL_PIXELS)
    return pygame.transform.scale(small, size)