from board import ChessBoard

# 🧭 Direction Vectors (delta_row, delta_col)
ROOK_DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP_DIRS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
QUEEN_DIRS = ROOK_DIRS + BISHOP_DIRS
KING_OFFSETS = QUEEN_DIRS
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
    """Generates single-step jumps for Knights and Kings."""
    moves = []
    start_sq = board.coords_to_square(r, c)

    for dr, dc in offsets:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc) and not is_friendly(board.grid[nr][nc], board.white_to_move):
            moves.append((start_sq, board.coords_to_square(nr, nc)))

    return moves


def get_sliding_moves(board, r, c, directions):
    """Generates ray-casting slides for Rooks, Bishops, and Queens."""
    moves = []
    start_sq = board.coords_to_square(r, c)

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        while in_bounds(nr, nc):
            target = board.grid[nr][nc]
            if is_friendly(target, board.white_to_move):
                break  # Blocked by our own piece
            moves.append((start_sq, board.coords_to_square(nr, nc)))
            if is_enemy(target, board.white_to_move):
                break  # Captured enemy piece, stop sliding
            nr += dr
            nc += dc

    return moves


def get_pawn_moves(board, r, c):
    """Generates 1-step pushes, 2-step opening jumps, and diagonal captures."""
    moves = []
    start_sq = board.coords_to_square(r, c)
    direction = -1 if board.white_to_move else 1
    start_row = 6 if board.white_to_move else 1

    # 1. Forward 1 square
    one_step_r = r + direction
    if in_bounds(one_step_r, c) and board.grid[one_step_r][c] == '.':
        moves.append((start_sq, board.coords_to_square(one_step_r, c)))

        # 2. Forward 2 squares from starting rank
        two_step_r = r + 2 * direction
        if r == start_row and board.grid[two_step_r][c] == '.':
            moves.append((start_sq, board.coords_to_square(two_step_r, c)))

    # 3. Diagonal captures
    for dc in (-1, 1):
        nr, nc = r + direction, c + dc
        if in_bounds(nr, nc) and is_enemy(board.grid[nr][nc], board.white_to_move):
            moves.append((start_sq, board.coords_to_square(nr, nc)))

    return moves


def get_pseudo_legal_moves(board):
    """Generates all raw piece moves before checking King safety."""
    all_moves = []

    for r in range(8):
        for c in range(8):
            piece = board.grid[r][c]
            if not is_friendly(piece, board.white_to_move):
                continue

            p_type = piece.upper()
            if p_type == 'P':
                all_moves.extend(get_pawn_moves(board, r, c))
            elif p_type == 'N':
                all_moves.extend(get_jumper_moves(board, r, c, KNIGHT_OFFSETS))
            elif p_type == 'K':
                all_moves.extend(get_jumper_moves(board, r, c, KING_OFFSETS))
            elif p_type == 'R':
                all_moves.extend(get_sliding_moves(board, r, c, ROOK_DIRS))
            elif p_type == 'B':
                all_moves.extend(get_sliding_moves(board, r, c, BISHOP_DIRS))
            elif p_type == 'Q':
                all_moves.extend(get_sliding_moves(board, r, c, QUEEN_DIRS))

    return all_moves


def is_king_attacked(board, white_king):
    """Returns True if the given side's King is currently in check."""
    king_char = 'K' if white_king else 'k'
    king_sq = None

    for r in range(8):
        for c in range(8):
            if board.grid[r][c] == king_char:
                king_sq = board.coords_to_square(r, c)
                break

    original_turn = board.white_to_move
    board.white_to_move = not white_king
    opponent_moves = get_pseudo_legal_moves(board)
    board.white_to_move = original_turn

    return any(end_sq == king_sq for (_, end_sq) in opponent_moves)


def get_legal_moves(board):
    """Simulates every move and keeps only moves that leave our King safe."""
    legal_moves = []
    moving_side_is_white = board.white_to_move

    for start_sq, end_sq in get_pseudo_legal_moves(board):
        captured = board.make_move(start_sq, end_sq)
        if not is_king_attacked(board, moving_side_is_white):
            legal_moves.append((start_sq, end_sq))
        board.undo_move(start_sq, end_sq, captured)

    return legal_moves


if __name__ == "__main__":
    game = ChessBoard()
    legal = get_legal_moves(game)
    print(f"♟️ Starting position legal moves: {len(legal)} (Expected: 20)")
