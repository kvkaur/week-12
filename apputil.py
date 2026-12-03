import numpy as np
from IPython.display import clear_output
import time
import seaborn as sns
import matplotlib.pyplot as plt


def update_board(current_board):
    # Get the size of the board
    rows, cols = current_board.shape

    # Add dead cells around the edges
    padded = np.pad(current_board, 1, mode="constant")

    # Create a new board
    updated_board = np.zeros_like(current_board)

    for row in range(rows):
        for col in range(cols):
            # Count the eight neighboring cells
            neighbors = (
                np.sum(padded[row:row + 3, col:col + 3])
                - current_board[row, col]
            )

            # Living cells survive with 2 or 3 neighbors
            if current_board[row, col] == 1:
                if neighbors == 2 or neighbors == 3:
                    updated_board[row, col] = 1

            # Dead cells become alive with exactly 3 neighbors
            elif neighbors == 3:
                updated_board[row, col] = 1

    return updated_board


def show_game(game_board, n_steps=10, pause=0.5):
    """
    Show `n_steps` of Conway's Game of Life, given the `update_board` function.

    Parameters
    ----------
    game_board : numpy.ndarray
        A binary array representing the initial starting conditions for Conway's Game of Life. In this array, ` represents a "living" cell and 0 represents a "dead" cell.
    n_steps : int, optional
        Number of game steps to run through, by default 10
    pause : float, optional
        Number of seconds to wait between steps, by default 0.5
    """
    for step in range(n_steps):
        clear_output(wait=True)

        # update board
        game_board = update_board(game_board)

        # show board
        sns.heatmap(game_board, cmap='tab20c_r', 
                    cbar=False, square=True, linewidths=1)
        plt.title(f'Board State at Step {step + 1}')
        plt.show()

        # wait for the next step
        if step + 1 < n_steps:
            time.sleep(pause)