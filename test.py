from omok_utils import *

# 1. 심화 B 테스트 (금지 자리 판별 및 빈 칸 복원)
board = make_board()
for r, c in [(5, 6), (5, 7), (3, 8), (4, 8)]:
    board[r][c] = BLACK
print(is_forbidden(board, 5, 8, BLACK))   # True (3-3 자리)
print(board[5][8])                        # · (빈 칸으로 되돌렸는지)
print(is_forbidden(board, 5, 9, BLACK))   # False (다른 자리)
print(is_forbidden(board, 5, 8, WHITE))   # False (백은 금지 없음)

# 2. 심화 A 테스트 (흑 장목 금지 · 백 6목 승리)
board = make_board()
for c in range(2, 8):                     # (7,2)~(7,7) 흑 6개
    board[7][c] = BLACK
print(is_win(board, 7, 7), is_overline(board, 7, 7))   # False True
board[7][2] = EMPTY                       # 하나 빼면 5개
print(is_win(board, 7, 7), is_overline(board, 7, 7))   # True False
for c in range(2, 8):
    board[7][c] = WHITE                   # 같은 6개를 백으로
print(is_win(board, 7, 7))                             # True