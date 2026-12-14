from omok_utils import *

board = make_board()
for r, c in [(5, 6), (5, 7), (3, 8), (4, 8)]:
    board[r][c] = BLACK
print(is_forbidden(board, 5, 8, BLACK)) # 3-3 자리
print(board[5][8]) # 되돌렸는지
print(is_forbidden(board, 5, 9, BLACK)) # 다른 자리