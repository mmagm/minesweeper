import pygame
from board import Board
from game import GameState
from autoplayer import AutoPlayer
from gui import Renderer, EventHandler
from gui.state_machine import GameStateMachine, State


LEVELS = {
    "1": {"rows": 9, "cols": 9, "mines": 10, "cell_size": 40, "name": "Beginner"},
    "2": {"rows": 16, "cols": 16, "mines": 40, "cell_size": 28, "name": "Intermediate"},
    "3": {"rows": 16, "cols": 30, "mines": 99, "cell_size": 24, "name": "Expert"},
}

PANEL_HEIGHT = 40
FOOTER_HEIGHT = 30


def main():
    pygame.init()

    difficulty = "2"
    level = LEVELS[difficulty]
    rows, cols, mines = level["rows"], level["cols"], level["mines"]
    cell_size = level["cell_size"]

    screen = pygame.display.set_mode(
        (cols * cell_size, rows * cell_size + PANEL_HEIGHT + FOOTER_HEIGHT)
    )
    pygame.display.set_caption("Minesweeper")
    font = pygame.font.Font(None, 36)
    font_small = pygame.font.Font(None, 24)

    sm = GameStateMachine()
    board, game, renderer, event_handler = None, None, None, None
    auto_playing = False
    auto_player = None
    auto_move_counter = 0

    def init_game():
        nonlocal \
            board, \
            game, \
            renderer, \
            event_handler, \
            rows, \
            cols, \
            mines, \
            cell_size, \
            auto_player, \
            auto_playing
        board = Board(rows, cols, mines)
        board.calculate()
        game = GameState(board)
        renderer = Renderer(board, screen, cell_size)
        event_handler = EventHandler(board, cell_size, PANEL_HEIGHT)
        auto_player = AutoPlayer(board)
        auto_playing = False

    init_game()
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if sm.is_idle() or sm.is_over():
                    if event.button == 1:
                        sm.start()
                        init_game()
                        cell = event_handler.get_cell_at(event.pos)
                        if cell:
                            game.open_cell(cell[0], cell[1])
                elif sm.is_playing():
                    event_handler.handle_mouse(event, game)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_a:
                    if sm.is_playing():
                        auto_playing = not auto_playing
                elif event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    difficulty = str(event.key - pygame.K_0)
                    level = LEVELS[difficulty]
                    rows, cols, mines = level["rows"], level["cols"], level["mines"]
                    cell_size = level["cell_size"]
                    screen = pygame.display.set_mode(
                        (
                            cols * cell_size,
                            rows * cell_size + PANEL_HEIGHT + FOOTER_HEIGHT,
                        )
                    )
                    sm.reset()
                    init_game()
                elif sm.is_over() and event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    sm.reset()
                    init_game()

        if sm.is_playing() and game.is_game_over():
            auto_playing = False
            if game.explosed:
                game.reveal_all_mines()
                sm.lose()
            else:
                sm.win()

        if sm.is_playing() and auto_playing and not game.is_game_over():
            done = auto_player.make_move(game)
            if done:
                auto_playing = False
            auto_move_counter += 1
            pygame.time.wait(100)

        screen.fill((100, 100, 100))
        pygame.draw.rect(
            screen,
            (180, 180, 180),
            (0, PANEL_HEIGHT, screen.get_width(), rows * cell_size),
        )
        renderer.draw_board(getattr(game, "exploded_pos", None), PANEL_HEIGHT)

        pygame.draw.rect(screen, (80, 80, 80), (0, 0, screen.get_width(), PANEL_HEIGHT))

        if sm.is_playing():
            mines_txt = font.render(str(game.mines_left), True, (255, 255, 255))
            level_txt = font_small.render(level["name"], True, (200, 200, 200))
            screen.blit(
                mines_txt, (10, PANEL_HEIGHT // 2 - mines_txt.get_height() // 2)
            )
            screen.blit(
                level_txt,
                (
                    screen.get_width() - level_txt.get_width() - 10,
                    PANEL_HEIGHT // 2 - level_txt.get_height() // 2,
                ),
            )
        elif sm.state == State.WIN:
            txt = font.render(f"YOU WIN! {sm.time_str}", True, (0, 255, 0))
            screen.blit(txt, (10, PANEL_HEIGHT // 2 - txt.get_height() // 2))
        elif sm.state == State.LOSE:
            txt = font.render(f"GAME OVER! {sm.time_str}", True, (255, 0, 0))
            screen.blit(txt, (10, PANEL_HEIGHT // 2 - txt.get_height() // 2))

        footer_top = PANEL_HEIGHT + rows * cell_size
        pygame.draw.rect(
            screen, (80, 80, 80), (0, footer_top, screen.get_width(), FOOTER_HEIGHT)
        )

        if sm.is_idle():
            txt = font_small.render(
                "Click to start  |  1/2/3 - difficulty  |  A - auto play",
                True,
                (180, 180, 180),
            )
            screen.blit(
                txt,
                (
                    screen.get_width() // 2 - txt.get_width() // 2,
                    footer_top + FOOTER_HEIGHT // 2 - txt.get_height() // 2,
                ),
            )
        elif sm.is_playing():
            time_txt = font.render(f"Time: {sm.time_str}", True, (255, 255, 255))
            screen.blit(
                time_txt,
                (10, footer_top + FOOTER_HEIGHT // 2 - time_txt.get_height() // 2),
            )
            if auto_playing:
                auto_txt = font_small.render(
                    f"Auto: {auto_move_counter}", True, (100, 200, 255)
                )
                screen.blit(
                    auto_txt,
                    (
                        screen.get_width() - auto_txt.get_width() - 10,
                        footer_top + FOOTER_HEIGHT // 2 - auto_txt.get_height() // 2,
                    ),
                )

        pygame.display.flip()

        if sm.is_playing():
            sm.timer_ms += clock.tick(60)
            if sm.timer_ms > sm.MAX_TIME_MS:
                sm.timer_ms = sm.MAX_TIME_MS

    pygame.quit()


if __name__ == "__main__":
    main()
