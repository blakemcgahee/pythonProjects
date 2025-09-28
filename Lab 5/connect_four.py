# defined function to print board
def print_board(board):
    print()
    # loop through each row stating from bottom
    for i in range(len(board) - 1, -1, -1):
        row = board[i]
        # print the row elements with a space delimiter
        print(' '.join(row))


# method to initialize the board
def initialize_board(num_rows, num_cols):
    # declare a 2d list to create the board with each spot set to be '-'
    board = [['-' for _ in range(num_cols)] for _ in range(num_rows)]
    # return results
    return board


# defined function to insert
def insert_token(board, col, token_type):
    row = -1
    # loop through the given column of the board
    for i in range(len(board)):
        # check if there is an empty spot in the column
        if board[i][col] == '-':
            # insert the token
            board[i][col] = token_type
            # save the row index and break the loop
            row = i
            break
    # return the row index
    return row


# method to check if the given player is the winner
def check_if_winner(board, col, row, token_type):
    # we need to check only horizontally and vertically
    # loop through the given row elements for horizontal checking
    for i in range(len(board[row]) - 3):
        # return true if we get four consecutive chips in the given row
        if (board[row][i] == token_type and
                board[row][i + 1] == token_type and
                board[row][i + 2] == token_type and
                board[row][i + 3] == token_type):
            return True

    # loop through the given column elements for vertical checking
    for i in range(len(board) - 3):
        # return true if we get four consecutive chips in the given column
        if (board[i][col] == token_type and
                board[i + 1][col] == token_type and
                board[i + 2][col] == token_type and
                board[i + 3][col] == token_type):
            return True

    # return false since no four chips are consecutively placed
    return False


# main function
def main():
    # input the height and length of the board
    height = int(input('What would you like the height of the board to be? '))
    length = int(input('What would you like the length of the board to be? '))

    # call the initialize_board() method to initialize the board
    board = initialize_board(height, length)

    # call the print_board() method to print the board
    print_board(board)

    # print player element
    print('\nPlayer 1: x\nPlayer 2: o')

    # set variables
    current_player = 1
    token = 'x'
    winner = 0

    while True:
        # input the column number from the current player
        column = int(input('\nPlayer ' + str(current_player) + ': Which column would you like to choose? '))

        # insert player's token in the board
        row = insert_token(board, column, token)

        # print board results after each insert
        print_board(board)

        # check for winner
        if row != -1 and check_if_winner(board, column, row, token) is True:
            winner = current_player
            break

        # check for no more moves, then exit as draw
        if not any('-' in col for col in board):
            break

        # switch player and token
        current_player = 2 if current_player == 1 else 1
        token = 'o' if token == 'x' else 'x'

    # the game is a draw if the winner is 0
    if winner == 0:
        print('\nDraw. Nobody wins.')
    # else display the winner player
    else:
        print('\nPlayer ' + str(winner) + ' won the game!')


# call main function
if __name__ == '__main__':
    main()
