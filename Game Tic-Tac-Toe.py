import random

def display_board(board):
    print()
    print(f' {board[0]} | {board[1]} | {board[2]} ')
    print('---|---|---')
    print(f' {board[3]} | {board[4]} | {board[5]} ')
    print('---|---|---')
    print(f' {board[6]} | {board[7]} | {board[8]} ')
    print()

def check_winner(board, player):
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for combo in win_combinations:
     if all(board[i] == player for i in combo):
            return True
    return False

def is_board_full(board):
    return ' ' not in board

def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if move < 0 or move > 8 or board[move] != ' ':
                print("Invalid move. Try again.")
            else:
                return move
        except ValueError:
            print("Please enter a number from 1 to 9.")

def computer_move(board):
    empty_indices = [i for i, spot in enumerate(board) if spot == ' ']
    return random.choice(empty_indices)

def play_game():
    board = [' '] * 9
    current_player = 'X'  # Player is X, Computer is O

    print("Welcome to Tic-Tac-Toe!")
    print("You are X, computer is O.")
    display_board(board)

    while True:
        if current_player == 'X':
            move = player_move(board)
        else:
            print("Computer's turn...")
            move = computer_move(board)

        board[move] = current_player
        display_board(board)

        if check_winner(board, current_player):
            print(f"{'You' if current_player == 'X' else 'Computer'} win!")
            break
        elif is_board_full(board):
            print("It's a tie!")
            break

        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()
v