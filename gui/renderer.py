import pygame
from .icon import Icon


class Renderer:
    def __init__(self, board, surface, cell_size=32):
        self.board = board
        self.surface = surface
        self.cell_size = cell_size

        self.icons = {
            'mine': Icon.mine(cell_size // 2),
            'flag': Icon.flag(cell_size // 2),
            'hidden': Icon.hidden(cell_size),
            'revealed': Icon.revealed(cell_size),
        }

    def draw_board(self, exploded_pos=None, offset_y=0):
        self.surface.fill((180, 180, 180))
        for x in range(self.board.rows):
            for y in range(self.board.cols):
                rect = pygame.Rect(y * self.cell_size, offset_y + x * self.cell_size,
                                   self.cell_size, self.cell_size)
                cell = self.board.cell(x, y)
                self.draw_cell(rect, cell, x, y, exploded_pos)

    def draw_cell(self, rect, cell, x, y, exploded_pos=None):
        if cell.is_showed():
            self._draw_revealed(rect, cell, x, y, exploded_pos)
        else:
            self._draw_hidden(rect, cell)

    def _draw_hidden(self, rect, cell):
        self.surface.blit(self.icons['hidden'], rect)
        if cell.is_marked():
            flag_rect = self.icons['flag'].get_rect(center=rect.center)
            self.surface.blit(self.icons['flag'], flag_rect)

    def _draw_revealed(self, rect, cell, x, y, exploded_pos=None):
        self.surface.blit(self.icons['revealed'], rect)
        if exploded_pos and cell.is_mined() and x == exploded_pos[0] and y == exploded_pos[1]:
            pygame.draw.rect(self.surface, (255, 80, 80), rect)
        if cell.is_mined():
            mine_rect = self.icons['mine'].get_rect(center=rect.center)
            self.surface.blit(self.icons['mine'], mine_rect)
        elif cell.is_valued():
            self._draw_number(rect, cell.number_of_mines())

    def _draw_number(self, rect, num):
        font = pygame.font.Font(None, self.cell_size - 8)
        colors = [(0, 0, 255), (0, 128, 0), (255, 0, 0), (0, 0, 128),
                  (128, 0, 0), (0, 128, 128), (0, 0, 0), (128, 128, 128)]
        color = colors[num - 1] if 1 <= num <= 8 else (0, 0, 0)
        text = font.render(str(num), True, color)
        text_rect = text.get_rect(center=rect.center)
        self.surface.blit(text, text_rect)