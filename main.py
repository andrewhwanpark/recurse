#!/usr/bin/env python3
"""
Simple Tic-Tac-Toe game for CLI
"""

import os
import sys
from typing import List, Optional, Tuple


class TicTacToe:
    def __init__(self):
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.game_over = False
        self.winner = None

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system("cls" if os.name == "nt" else "clear")

    def display_board(self):
        """Display the current game board"""
        print("\n" + "=" * 25)
        print("    TIC TAC TOE")
        print("=" * 25)
        print()
        print("    1   2   3")
        print("  ┌───┬───┬───┐")
        for i, row in enumerate(self.board):
            print(f"{i+1} │ {row[0]} │ {row[1]} │ {row[2]} │")
            if i < 2:
                print("  ├───┼───┼───┤")
        print("  └───┴───┴───┘")
        print()

    def get_move(self) -> Tuple[int, int]:
        """Get a valid move from the current player"""
        while True:
            try:
                print(f"Player {self.current_player}'s turn")
                move = input("Enter your move (row col, e.g., '1 2'): ").strip()

                if move.lower() in ["quit", "exit", "q"]:
                    print("Thanks for playing!")
                    sys.exit(0)

                parts = move.split()
                if len(parts) != 2:
                    print("Please enter two numbers separated by a space (e.g., '1 2')")
                    continue

                row, col = int(parts[0]) - 1, int(parts[1]) - 1

                if not (0 <= row <= 2 and 0 <= col <= 2):
                    print("Please enter numbers between 1 and 3")
                    continue

                if self.board[row][col] != " ":
                    print("That position is already taken!")
                    continue

                return row, col

            except ValueError:
                print("Please enter valid numbers")
            except KeyboardInterrupt:
                print("\nThanks for playing!")
                sys.exit(0)

    def make_move(self, row: int, col: int) -> bool:
        """Make a move on the board"""
        if self.board[row][col] != " ":
            return False

        self.board[row][col] = self.current_player
        return True

    def check_winner(self) -> Optional[str]:
        """Check if there's a winner"""
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != " ":
                return row[0]

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != " ":
                return self.board[0][col]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != " ":
            return self.board[0][0]

        if self.board[0][2] == self.board[1][1] == self.board[2][0] != " ":
            return self.board[0][2]

        return None

    def is_board_full(self) -> bool:
        """Check if the board is full"""
        return all(cell != " " for row in self.board for cell in row)

    def switch_player(self):
        """Switch to the other player"""
        self.current_player = "O" if self.current_player == "X" else "X"

    def play_game(self):
        """Main game loop"""
        self.clear_screen()
        print("Welcome to Tic-Tac-Toe!")
        print("Enter 'quit' or 'exit' at any time to stop playing")
        input("Press Enter to start...")

        while not self.game_over:
            self.clear_screen()
            self.display_board()

            # Get player move
            row, col = self.get_move()

            # Make the move
            if self.make_move(row, col):
                # Check for winner
                winner = self.check_winner()
                if winner:
                    self.game_over = True
                    self.winner = winner
                elif self.is_board_full():
                    self.game_over = True
                else:
                    self.switch_player()

        # Game over - show final result
        self.clear_screen()
        self.display_board()

        if self.winner:
            print(f"\n🎉 Congratulations! Player {self.winner} wins! 🎉")
        else:
            print("\n🤝 It's a tie! Great game! 🤝")

        print("\nThanks for playing Tic-Tac-Toe!")


def main():
    """Main function to run the game"""
    while True:
        game = TicTacToe()
        game.play_game()

        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if play_again not in ["y", "yes"]:
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
