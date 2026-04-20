from enum import Enum


class State(Enum):
    IDLE = 1
    PLAYING = 2
    WIN = 3
    LOSE = 4


class GameStateMachine:
    MAX_TIME_MS = 99 * 60 * 1000 + 99 * 1000 + 999

    def __init__(self):
        self.state = State.IDLE
        self.timer_ms = 0

    @property
    def time_str(self):
        total_ms = min(self.timer_ms, self.MAX_TIME_MS)
        mins = total_ms // 60000
        secs = (total_ms % 60000) // 1000
        ms = total_ms % 1000
        return f"{mins:02d}:{secs:02d}:{ms:03d}"

    def start(self):
        self.state = State.PLAYING
        self.timer_ms = 0

    def win(self):
        self.state = State.WIN

    def lose(self):
        self.state = State.LOSE

    def reset(self):
        self.state = State.IDLE
        self.timer_ms = 0

    def is_idle(self):
        return self.state == State.IDLE

    def is_playing(self):
        return self.state == State.PLAYING

    def is_over(self):
        return self.state in (State.WIN, State.LOSE)