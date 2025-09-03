# -*- coding: utf-8 -*-
"""
Created on Fri Oct 25 12:17:02 2024

@author: muska
"""

# Tic Tac Toe game in Python

# Creates a list named board with 9 empty spaces, representing the Tic-Tac-Toe grid.
board = [' ' for _ in range(9)]

# Defines a function to print the current state of the board.
def print_board():
    row1 = '| {} | {} | {} |'.format(board[0], board[1], board[2])
    row2 = '| {} | {} | {} |'.format(board[3], board[4], board[5])
    row3 = '| {} | {} | {} |'.format(board[6], board[7], board[8])

    # Prints the formatted rows to the console, providing a visual representation of the game board.
    print()
    print(row1)
    print(row2)
    print(row3)
    print()

# Function to handle player moves
def player_move(icon):
    if icon == 'X':
        number = 1
    elif icon == 'O':
        number = 2

    print("Your turn player {}".format(number))

    while True:
        try:
            choice = int(input("Enter your move (1-9): ").strip())
            if choice < 1 or choice > 9:
                print("Invalid input. Please choose a number between 1 and 9.")
                continue
            if board[choice - 1] == ' ':
                board[choice - 1] = icon
                break
            else:
                print("That space is taken! Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# Function to check for victory
def is_victory(icon):
    # Check horizontal, vertical, and diagonal conditions
    return (
        (board[0] == icon and board[1] == icon and board[2] == icon) or
        (board[3] == icon and board[4] == icon and board[5] == icon) or
        (board[6] == icon and board[7] == icon and board[8] == icon) or
        (board[0] == icon and board[3] == icon and board[6] == icon) or
        (board[1] == icon and board[4] == icon and board[7] == icon) or
        (board[2] == icon and board[5] == icon and board[8] == icon) or
        (board[0] == icon and board[4] == icon and board[8] == icon) or
        (board[2] == icon and board[4] == icon and board[6] == icon)
    )

# Main game loop
while True:
    print_board()
    player_move('X')
    if is_victory('X'):
        print_board()
        print("Player 1 wins! Congratulations!")
        break
    elif ' ' not in board:
        print_board()
        print("It's a tie!")
        break
    
    print_board()
    player_move('O')
    if is_victory('O'):
        print_board()
        print("Player 2 wins! Congratulations!")
        break