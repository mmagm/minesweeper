class AutoPlayer:
    def __init__(self, board):
        self.board = board
        # A player's flag is a guess until the clues independently prove it.
        self._known_mines = set()

    def make_move(self, game):
        """Play one logical step. Return True to stop automatic play."""
        if game.is_game_over():
            return True

        safe, mines = self._deduce_cells()
        self._known_mines.update(mines)
        for pos in sorted(mines):
            if not self.board.cell(*pos).is_marked():
                game.mark_cell(*pos)

        for pos in sorted(safe):
            if not self.board.cell(*pos).is_marked():
                game.open_cell(*pos)
                return game.is_game_over()

        # Newly proven mines can unlock another deduction on the next step.
        return not mines

    def _deduce_cells(self):
        """Each clue constrains the number of mines in its unknown neighbors."""
        unknown = set()
        clues = []
        for x in range(self.board.rows):
            for y in range(self.board.cols):
                cell = self.board.cell(x, y)
                if cell.is_showed():
                    clues.append(((x, y), cell.number_of_mines()))
                elif (x, y) not in self._known_mines:
                    unknown.add((x, y))

        constraints = {}
        if unknown:
            constraints[frozenset(unknown)] = self.board.mines - len(self._known_mines)
        for pos, value in clues:
            neighbors = set(self.board.neighbors(*pos))
            cells = frozenset(neighbors & unknown)
            if cells:
                constraints[cells] = value - len(neighbors & self._known_mines)

        safe = set()
        mines = set()

        def classify(cells, count):
            if count == 0:
                safe.update(cells)
            elif count == len(cells):
                mines.update(cells)

        for cells, count in constraints.items():
            classify(cells, count)
        if mines or any(not self.board.cell(*pos).is_marked() for pos in safe):
            return safe, mines

        for larger, count in constraints.items():
            for smaller, other_count in constraints.items():
                if smaller < larger:
                    classify(larger - smaller, count - other_count)
        return safe, mines
