import unittest

from autoplayer import AutoPlayer
from board import Board
from cell import Cell
from game import GameState


def make_game(rows, cols, mines):
    board = Board(rows, cols, 0)
    board.mines = len(mines)
    for pos in mines:
        board.board[board._idx(*pos)] = Cell(mined=True)
    board.calculate()
    return GameState(board), AutoPlayer(board)


class TestAutoPlayer(unittest.TestCase):
    def test_first_move_requires_player(self):
        game, auto = make_game(1, 3, [(0, 0)])
        self.assertTrue(auto.make_move(game))
        self.assertEqual(game._opened, 0)
        self.assertFalse(game.is_game_over())

    def test_ambiguous_move_with_wrong_flag(self):
        game, auto = make_game(1, 3, [(0, 0)])
        game.open_cell(0, 1)
        game.mark_cell(0, 2)
        self.assertTrue(auto.make_move(game))
        self.assertEqual(game._opened, 1)
        self.assertFalse(game.is_game_over())
        game.mark_cell(0, 2)
        game.open_cell(0, 2)
        self.assertTrue(game.is_over)

    def test_proven_mine_unlocks_safe_move(self):
        game, auto = make_game(1, 3, [(0, 1)])
        game.open_cell(0, 0)
        self.assertFalse(auto.make_move(game))
        self.assertTrue(game.board.cell(0, 1).is_marked())
        self.assertTrue(auto.make_move(game))
        self.assertTrue(game.is_over)
        self.assertFalse(game.explosed)

    def test_subset_proves_safe_move(self):
        game, auto = make_game(2, 4, [(0, 1), (0, 3)])
        game.open_cell(1, 0)
        game.open_cell(1, 1)
        self.assertFalse(auto.make_move(game))
        self.assertTrue(game.board.cell(0, 2).is_showed())
        self.assertFalse(game.explosed)

    def test_mine_free_board_can_be_opened_immediately(self):
        game, auto = make_game(2, 2, [])
        self.assertTrue(auto.make_move(game))
        self.assertTrue(game.is_over)


if __name__ == "__main__":
    unittest.main()
