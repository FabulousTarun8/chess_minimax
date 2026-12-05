import time
from board import ChessBoard
from moves import get_legal_moves, is_king_attacked
from minimax import find_best_move


def play_game():
    board = ChessBoard()
    print("Enter moves as 'e2e4' (or 'quit' to exit).\n")

    while True:
        board.display()
        legal_moves = get_legal_moves(board)

        if len(legal_moves) == 0:
            if is_king_attacked(board, board.white_to_move):
                winner = "Black (AI)" if board.white_to_move else "White"
                print(f"\nCheckmate! {winner} wins.")
            else:
                print("\nStalemate! Draw.")
            break

        if is_king_attacked(board, board.white_to_move):
            print("Check!")

        if board.white_to_move:
            move_str = input("\nYour move (e.g. e2e4): ").strip().lower()
            if move_str == "quit":
                break
            if len(move_str) == 4:
                start_sq, end_sq = move_str[:2], move_str[2:]
                if (start_sq, end_sq) in legal_moves:
                    board.make_move(start_sq, end_sq)
                    continue
            print("Illegal move, try again.")
        else:
            print("\nAI thinking...")
            start_time = time.time()
            best_move, score, nodes = find_best_move(board, depth=3)
            elapsed = round(time.time() - start_time, 2)
            board.make_move(best_move[0], best_move[1])
            print(f"AI played {best_move[0]}{best_move[1]} | Score: {score} | Nodes: {nodes} | Time: {elapsed}s\n")


if __name__ == "__main__":
    play_game()
