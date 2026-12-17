# Minesweeper

A Python and Pygame implementation of Minesweeper. Open every safe cell to win. Each number counts the mines in the eight surrounding cells. Opening an empty cell reveals the connected empty area and its numbered border. The game tracks elapsed time and the number of mines left to flag.

## Run

```sh
python3 -m pip install pygame
python3 main.py
```

## Difficulty

Press a number key to reset the board at that difficulty.

| Key | Level | Rows × columns | Mines |
| --- | --- | --- | --- |
| `1` | Beginner | 9 × 9 | 10 |
| `2` | Intermediate (default) | 16 × 16 | 40 |
| `3` | Expert | 16 × 30 | 99 |

## Controls

- **Left-click** a cell to start a game or reveal it during play.
- **Left-click an open number** to reveal its unflagged neighbors when the adjacent flag count matches the number. A misplaced flag can expose a mine.
- **Right-click** a hidden cell to place or remove a flag.
- **Space** or **Enter** resets the board after a win or loss.
- **Esc** quits the game.

## Autoplayer

Make the first move, then press **A** to toggle the autoplayer. It uses revealed numbers and the total mine count to flag proven mines and open safe cells step by step. When it cannot prove another move, it stops. Continue manually and press **A** to resume.
