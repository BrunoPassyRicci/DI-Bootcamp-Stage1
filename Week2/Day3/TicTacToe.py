# ===================================
# JOGO DA VELHA - TIC TAC TOE
# Irmandade do Véu Eterno
# ===================================

def display_board(board):
    print(board[0][0] + ' | ' + board[0][1] + ' | ' + board[0][2])
    print('-----------')
    print(board[1][0] + ' | ' + board[1][1] + ' | ' + board[1][2])
    print('-----------')
    print(board[2][0] + ' | ' + board[2][1] + ' | ' + board[2][2])


def player_input(player, board):
    while True:
        line = int(input(f"Player {player}, choose a LINE (0, 1 ou 2): "))
        column = int(input(f"Player {player}, choose a COLUMN (0, 1 ou 2): "))
        if 0 <= line <= 2 and 0 <= column <= 2 and board[line][column] == ' ':
            return line, column
        else:
            print('Invalid play! Try again.')


def check_win(board, player):
    # Verificar LINHAS
    for i in range(3):
        if board[i][0] == player and board[i][1] == player and board[i][2] == player:
            return True

    # Verificar COLUNAS
    for i in range(3):
        if board[0][i] == player and board[1][i] == player and board[2][i] == player:
            return True

    # Verificar DIAGONAL PRINCIPAL
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True

    # Verificar DIAGONAL SECUNDÁRIA
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True

    return False


def check_tie(board):
    for line in board:
        for cell in line:
            if cell == ' ':
                return False
    return True


def play():
    board = [
        [' ', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]
    current_player = 'X'
    game_over = False

    while not game_over:
        display_board(board)
        line, column = player_input(current_player, board)
        board[line][column] = current_player

        if check_win(board, current_player):
            display_board(board)
            print(f"Player {current_player} won!")
            game_over = True
        elif check_tie(board):
            display_board(board)
            print("It's a tie!")
            game_over = True
        else:
            if current_player == 'X':
                current_player = 'O'
            else:
                current_player = 'X'


play()