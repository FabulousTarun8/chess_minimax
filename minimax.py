from board import ChessBoard
from moves import get_legal_moves, is_king_attacked
from evaluate import evaluate_board

nodes_evaluated = 0


def minimax(board, depth, alpha, beta, maximizing_player):
    global nodes_evaluated
    nodes_evaluated += 1

    legal_moves = get_legal_moves(board)

    if len(legal_moves) == 0:
        if is_king_attacked(board, board.white_to_move):
            return (-99999 - depth) if board.white_to_move else (99999 + depth)
        return 0

    if depth == 0:
        return evaluate_board(board)

    if maximizing_player:
        max_eval = -999999
        for start_sq, end_sq in legal_moves:
            captured = board.make_move(start_sq, end_sq)
            eval_score = minimax(board, depth - 1, alpha, beta, False)
            board.undo_move(start_sq, end_sq, captured)

            max_eval = max(max_eval, eval_score)
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = 999999
        for start_sq, end_sq in legal_moves:
            captured = board.make_move(start_sq, end_sq)
            eval_score = minimax(board, depth - 1, alpha, beta, True)
            board.undo_move(start_sq, end_sq, captured)

            min_eval = min(min_eval, eval_score)
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval


def find_best_move(board, depth=3):
    global nodes_evaluated
    nodes_evaluated = 0

    best_move = None
    alpha = -999999
    beta = 999999

    if board.white_to_move:
        best_score = -999999
        for start_sq, end_sq in get_legal_moves(board):
            captured = board.make_move(start_sq, end_sq)
            score = minimax(board, depth - 1, alpha, beta, False)
            board.undo_move(start_sq, end_sq, captured)

            if score > best_score:
                best_score = score
                best_move = (start_sq, end_sq)
            alpha = max(alpha, best_score)
    else:
        best_score = 999999
        for start_sq, end_sq in get_legal_moves(board):
            captured = board.make_move(start_sq, end_sq)
            score = minimax(board, depth - 1, alpha, beta, True)
            board.undo_move(start_sq, end_sq, captured)

            if score < best_score:
                best_score = score
                best_move = (start_sq, end_sq)
            beta = min(beta, best_score)

    return best_move, best_score, nodes_evaluated
