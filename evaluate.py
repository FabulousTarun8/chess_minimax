from board import ChessBoard

PIECE_VALUES = {
    'P': 100, 'N': 320, 'B': 330, 'R': 500, 'Q': 900, 'K': 20000
}

KNIGHT_PST = [
    [-50, -40, -30, -30, -30, -30, -40, -50],
    [-40, -20,   0,   0,   0,   0, -20, -40],
    [-30,   0,  10,  15,  15,  10,   0, -30],
    [-30,   5,  15,  20,  20,  15,   5, -30],
    [-30,   0,  15,  20,  20,  15,   0, -30],
    [-30,   5,  10,  15,  15,  10,   5, -30],
    [-40, -20,   0,   5,   5,   0, -20, -40],
    [-50, -40, -30, -30, -30, -30, -40, -50],
]

PAWN_PST = [
    [ 0,  0,  0,  0,  0,  0,  0,  0],
    [50, 50, 50, 50, 50, 50, 50, 50],
    [10, 10, 20, 30, 30, 20, 10, 10],
    [ 5,  5, 10, 25, 25, 10,  5,  5],
    [ 0,  0,  0, 20, 20,  0,  0,  0],
    [ 5, -5,-10,  0,  0,-10, -5,  5],
    [ 5, 10, 10,-20,-20, 10, 10,  5],
    [ 0,  0,  0,  0,  0,  0,  0,  0],
]

def get_positional_bonus(piece, r, c):
    """Returns heatmap bonus from the piece's own perspective."""
    table_row = r if piece.isupper() else (7 - r)
    p_type = piece.upper()
    if p_type == 'N':
        return KNIGHT_PST[table_row][c]
    if p_type == 'P':
        return PAWN_PST[table_row][c]
    return 0

def evaluate_board(board):
    """Returns total score (+ = White ahead, - = Black ahead)."""
    score = 0
    for r in range(8):
        for c in range(8):
            piece = board.grid[r][c]
            if piece == ".":
                continue
            value = PIECE_VALUES[piece.upper()] + get_positional_bonus(piece, r, c)
            if piece.isupper():
                score += value
            else:
                score -= value
    return score

if __name__ == "__main__":
    game = ChessBoard()
    print("⚖️ Starting board score:", evaluate_board(game), "(Should be 0!)")

    game.make_move("e2", "e4")
    print("📈 Score after 1. e2e4:", evaluate_board(game), "(White gains +40 center bonus!)")
