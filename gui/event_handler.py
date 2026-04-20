import pygame


class EventHandler:
    def __init__(self, board, cell_size, offset_y=0):
        self.board = board
        self.cell_size = cell_size
        self.offset_y = offset_y

    def get_cell_at(self, pos):
        x, y = pos
        col = x // self.cell_size
        row = (y - self.offset_y) // self.cell_size
        if 0 <= row < self.board.rows and 0 <= col < self.board.cols:
            return row, col
        return None

    def handle_mouse(self, event, game):
        if event.type == pygame.MOUSEBUTTONDOWN:
            cell = self.get_cell_at(event.pos)
            if cell is None:
                return

            if event.button == 1:
                cell_obj = self.board.cell(cell[0], cell[1])
                if cell_obj.is_showed() and cell_obj.is_valued():
                    game.discover_cell(cell[0], cell[1])
                else:
                    game.open_cell(cell[0], cell[1])
            elif event.button == 3:
                game.mark_cell(cell[0], cell[1])
