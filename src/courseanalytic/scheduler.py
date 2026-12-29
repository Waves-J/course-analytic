"""
Module to deal with scheduling review cards using the SM2 algorithm.
"""

from dataclasses import dataclass
from math import ceil

@dataclass
class State:
    """Class for keeping track of SM2 state of a card."""
    ef: float = 2.5
    repetitions: int = 0
    interval: int = 0

def process_review(state: State, quality: int) -> State:
    """ Function to process a review of a card."""
    if quality < 0 or quality > 5:
        raise ValueError("Quality of review must be between 0-5 as an integer.")

    new_state = State()

    if quality < 3:
        new_state.ef = state.ef
        new_state.repetitions = 0
        new_state.interval = 1

    else:
        new_state.ef = state.ef + (0.1-(5-quality)*(0.08+(5-quality)*0.02))
        if new_state.ef < 1.3:
            new_state.ef = 1.3
        new_state.repetitions = state.repetitions + 1
        new_state.interval = interval(new_state.repetitions, new_state.ef, state.interval)

    return new_state

def interval(n: int, ef: float, old_interval: int) -> int:
    if n == 1:
        return 1
    elif n == 2:
        return 6
    else:
        return ceil(old_interval * ef)
