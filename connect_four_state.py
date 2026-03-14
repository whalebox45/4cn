'''
Basic Connect Four game for Monte Carlo Tree Search (MCTS) implementation.
'''
class ConnectFourState:

    def __init__(self, board=None, turn=1, heights=None, last_move=None):
        self.board = board if board is not None else (0,) * 42
        self.turn = turn
        self.heights = heights if heights else (0,) * 7
        self.last_move = last_move
    
    def get_legal_moves(self):
        return [col for col, height in enumerate(self.heights) if height < 6]
    
    def drop_piece(self, column):
        
        row = self.heights[column]

        new_board = list(self.board)
        new_board[row * 7 + column] = self.turn

        new_heights = list(self.heights)
        new_heights[column] += 1

        return ConnectFourState(
            board=tuple(new_board),
            turn=3 - self.turn,
            heights=tuple(new_heights),
            last_move=(row, column)
        )
    
    '''
        returns (gameover, winner)
    '''
    def get_gameover_result(self): 
        if self.last_move is None:
            return False, 0
        
        row, col = self.last_move
        player = self.board[row * 7 + col] # The player who made the last move

        
        directions = [
            (0, 1),   # Horizontal
            (1, 0),   # Vertical
            (1, 1),   # Diagonal /
            (1, -1)   # Diagonal \
        ]

        for dr, dc in directions:
            # Count pieces in forward direction
            count = 1
            r, c = row + dr, col + dc
            while 0 <= r < 6 and 0 <= c < 7 and self.board[r * 7 + c] == player:
                count += 1
                r += dr
                c += dc

            # Count pieces in backward direction
            r, c = row - dr, col - dc
            while 0 <= r < 6 and 0 <= c < 7 and self.board[r * 7 + c] == player:
                count += 1
                r -= dr
                c -= dc
            
            if count >= 4:
                return True, player # current player wins
        
        if self.is_full:
            return True, 0 # draw

        return False, 0 # not yet gameover

    @property
    def is_full(self):
        return all(height == 6 for height in self.heights)
    
    # for scoring weighted playouts in MCTS
    def get_score(self, player_id):
        is_gameover, winner = self.get_gameover_result()
        if not is_gameover:
            return 0 # non-terminal state
        if winner == 0: 
            return 0.5 # draw
        return 1.0 if winner == player_id else 0.0 # win or loss
    
    def __str__(self):
        symbols = ['.', 'X', 'O']
        rows = []
        for r in range(5, -1, -1):
            row = ' '.join(symbols[self.board[r * 7 + c]] for c in range(7))
            rows.append(row)
        return '\n'.join(rows)