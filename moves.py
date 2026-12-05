from board import ChessBoard

ROOK_DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP_DIRS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
QUEEN_DIRS = ROOK_DIRS + BISHOP_DIRS
KNIGHT_OFFSETS = [
    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
    (1, -2),  (1, 2),  (2, -1),  (2, 1)
]

def in_bounds(r, c):
    return 0 <= r < 8 and 0 <= c < 8

def is_friendly(piece, white_to_move):
    if piece == '.':
        return False
    return piece.isupper() if white_to_move else piece.islower()

def is_enemy(piece, white_to_move):
    if piece == '.':
        return False
    return piece.islower() if white_to_move else piece.isupper()


def get_jumper_moves(board, r, c, offsets):
    """Generates moves for Knights and Kings (single-step jumps)."""
    moves = []
    start_sq = board.coords_to_square(r, c)

    for dr, dc in offsets:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc) and not is_friendly(board.grid[nr][nc], board.white_to_move):
            end_sq = board.coords_to_square(nr, nc)
            moves.append((start_sq, end_sq))

    return moves


def get_sliding_moves(board, r, c, directions):
    """Generates ray-casting moves for Rooks, Bishops, and Queens."""
    moves = []
    start_sq = board.coords_to_square(r, c)

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        while in_bounds(nr, nc):
            target = board.grid[nr][nc]
            if is_friendly(target, board.white_to_move):
                break  # Blocked by our own piece!
            moves.append((start_sq, board.coords_to_square(nr, nc)))
            if is_enemy(target, board.white_to_move):
                break  # Captured enemy piece, ray stops here!
            nr += dr
            nc += dc

    return moves


if __name__ == "__main__":
    test_board = ChessBoard()
    test_board.grid = [['.' for _ in range(8)] for _ in range(8)]
    test_board.grid[4][3] = 'R'  # White Rook on d4
    test_board.grid[1][3] = 'p'  # Enemy Black Pawn on d7 (blocks Rook!)
    test_board.grid[7][6] = 'N'  # White Knight on g1

    test_board.display()
    print("\n♖ Rook moves from d4:", get_sliding_moves(test_board, 4, 3, ROOK_DIRS))
    print("♘ Knight moves from g1:", get_jumper_moves(test_board, 7, 6, KNIGHT_OFFSETS))