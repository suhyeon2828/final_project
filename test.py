from omok_utils import *

board = make_board()
for c in range(2, 8): # (7,2)~(7,7) 흑 6개
    board[7][c] = BLACK
print(is_win(board, 7, 7), is_overline(board, 7, 7))
board[7][2] = EMPTY # 하나 빼면 5개
print(is_win(board, 7, 7), is_overline(board, 7, 7))
for c in range(2, 8):
    board[7][c] = WHITE # 같은 6개를 백으로
print(is_win(board, 7, 7))