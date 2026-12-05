PIECE_SYMBOLS = {
    'r': '♜', 'n': '♞', 'b': '♝', 'q': '♛', 'k': '♚', 'p': '♟',
    'R': '♖', 'N': '♘', 'B': '♗', 'Q': '♕', 'K': '♔', 'P': '♙',
    '.': '·'
}

class ChessBoard:
    def __init__(self):
        self.grid = [
            ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
            ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'],
        ]
        self.white_to_move = True

    def display(self):
        """display the board"""
        for row in range(8):
            print(8-row, end=" ")
            for icon in self.grid[row]:
                print(PIECE_SYMBOLS[icon], end=" ")
            print()
        print(" ", end=" ")
        for letter in "abcdefgh":
            print(letter, end=" ")
        print()

    def square_to_coords(self, square):
            """Convert 'e2' -> (6, 4)"""
            return (8 - int(square[1]), "abcdefgh".index(square[0]))

    def coords_to_square(self, row, col):
        return "abcdefgh"[col] + str(8 - row)

    def make_move(self, start_sq, end_sq):
        """Move piece from start_sq to end_sq and return any captured piece."""
        r1, c1 = self.square_to_coords(start_sq)
        r2, c2 = self.square_to_coords(end_sq)
        captured_piece = self.grid[r2][c2]
        self.grid[r2][c2] = self.grid[r1][c1]
        self.grid[r1][c1] = "."
        self.white_to_move = not self.white_to_move
        return captured_piece

    def undo_move(self, start_sq, end_sq, captured_piece):
        """Rewind a move and restore captured_piece."""
        r1, c1 = self.square_to_coords(start_sq)
        r2, c2 = self.square_to_coords(end_sq)
        self.grid[r1][c1] = self.grid[r2][c2]
        self.grid[r2][c2] = captured_piece
        self.white_to_move = not self.white_to_move

if __name__ == "__main__":
    game = ChessBoard()
    game.display()
