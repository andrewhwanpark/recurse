#!/usr/bin/env python3
"""
Simple Tic-Tac-Toe game for CLI
"""

import os
import sys
from typing import List, Optional, Tuple


class TicTacToe:
    def __init__(self, game_mode="human_vs_human"):
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.game_over = False
        self.winner = None
        self.game_mode = game_mode  # "human_vs_human" or "human_vs_computer"
        self.human_player = "X"  # Human always plays X
        self.computer_player = "O"  # Computer always plays O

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

    def get_available_moves(self) -> List[Tuple[int, int]]:
        """Get all available moves on the board"""
        moves = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == " ":
                    moves.append((i, j))
        return moves

    def minimax(
        self,
        board: List[List[str]],
        depth: int,
        is_maximizing: bool,
        alpha: int = -float("inf"),
        beta: int = float("inf"),
    ) -> int:
        """
        Minimax algorithm with alpha-beta pruning for optimal computer play
        Returns the best score for the current board state
        """
        # Check terminal states
        winner = self.check_winner_for_board(board)
        if winner == self.computer_player:
            return 10 - depth  # Prefer faster wins
        elif winner == self.human_player:
            return -10 + depth  # Prefer slower losses
        elif self.is_board_full_for_board(board):
            return 0  # Tie

        if is_maximizing:
            max_eval = -float("inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == " ":
                        board[i][j] = self.computer_player
                        eval_score = self.minimax(board, depth + 1, False, alpha, beta)
                        board[i][j] = " "  # Undo move
                        max_eval = max(max_eval, eval_score)
                        alpha = max(alpha, eval_score)
                        if beta <= alpha:
                            break  # Beta cutoff
            return max_eval
        else:
            min_eval = float("inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == " ":
                        board[i][j] = self.human_player
                        eval_score = self.minimax(board, depth + 1, True, alpha, beta)
                        board[i][j] = " "  # Undo move
                        min_eval = min(min_eval, eval_score)
                        beta = min(beta, eval_score)
                        if beta <= alpha:
                            break  # Alpha cutoff
            return min_eval

    def get_best_move(self) -> Tuple[int, int]:
        """Get the best move for the computer using minimax"""
        best_score = -float("inf")
        best_move = None

        for i in range(3):
            for j in range(3):
                if self.board[i][j] == " ":
                    # Try this move
                    self.board[i][j] = self.computer_player
                    score = self.minimax(self.board, 0, False)
                    self.board[i][j] = " "  # Undo move

                    if score > best_score:
                        best_score = score
                        best_move = (i, j)

        return best_move

    def check_winner_for_board(self, board: List[List[str]]) -> Optional[str]:
        """Check winner for a given board state (used by minimax)"""
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] != " ":
                return row[0]

        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != " ":
                return board[0][col]

        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != " ":
            return board[0][0]

        if board[0][2] == board[1][1] == board[2][0] != " ":
            return board[0][2]

        return None

    def is_board_full_for_board(self, board: List[List[str]]) -> bool:
        """Check if board is full for a given board state (used by minimax)"""
        return all(cell != " " for row in board for cell in row)

    def get_computer_move(self) -> Tuple[int, int]:
        """Get computer's move - either optimal or random for variety"""
        # Use minimax for optimal play
        return self.get_best_move()

    def play_game(self):
        """Main game loop"""
        self.clear_screen()
        print("Welcome to Tic-Tac-Toe!")

        if self.game_mode == "human_vs_computer":
            print("🤖 You're playing against the computer!")
            print("You are X, Computer is O")
        else:
            print("👥 Two-player mode!")
            print("Player 1 is X, Player 2 is O")

        print("Enter 'quit' or 'exit' at any time to stop playing")
        input("Press Enter to start...")

        while not self.game_over:
            self.clear_screen()
            self.display_board()

            # Get move based on current player and game mode
            if (
                self.game_mode == "human_vs_computer"
                and self.current_player == self.computer_player
            ):
                # Computer's turn
                print("🤖 Computer is thinking...")
                row, col = self.get_computer_move()
                print(f"Computer plays: {row + 1} {col + 1}")
                input("Press Enter to continue...")
            else:
                # Human player's turn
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
            if self.game_mode == "human_vs_computer":
                if self.winner == self.human_player:
                    print(f"\n🎉 Congratulations! You beat the computer! 🎉")
                else:
                    print(f"\n🤖 The computer wins! Better luck next time! 🤖")
            else:
                print(f"\n🎉 Congratulations! Player {self.winner} wins! 🎉")
        else:
            print("\n🤝 It's a tie! Great game! 🤝")

        print("\nThanks for playing Tic-Tac-Toe!")


def get_game_mode() -> str:
    """Get game mode from user"""
    while True:
        print("\n" + "=" * 40)
        print("    TIC TAC TOE - GAME MODE SELECTION")
        print("=" * 40)
        print("1. 👥 Human vs Human")
        print("2. 🤖 Human vs Computer (Optimal AI)")
        print("3. 🚪 Exit")
        print("=" * 40)

        choice = input("Choose game mode (1-3): ").strip()

        if choice == "1":
            return "human_vs_human"
        elif choice == "2":
            return "human_vs_computer"
        elif choice == "3":
            print("Thanks for playing! Goodbye!")
            sys.exit(0)
        else:
            print("Please enter 1, 2, or 3")


def main():
    """Main function to run the game"""
    while True:
        game_mode = get_game_mode()
        game = TicTacToe(game_mode)
        game.play_game()

        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if play_again not in ["y", "yes"]:
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
