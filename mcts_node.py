import math

class MCTSNode:
    def __init__(self, state, parent=None, move=None):
        self.state = state        # 當前的 ConnectFourState
        self.parent = parent      # 父節點
        self.move = move          # 是下在哪一欄來到這裡的
        
        self.children = []        # 子節點列表
        self.wins = 0             # 累計獎勵 (Wins)
        self.visits = 0           # 訪問次數 (N)
        
        # 尚未探索過的合法動作
        self.untried_moves = state.get_legal_moves()

    @property
    def is_fully_expanded(self):
        """這個節點是否已經完全展開（所有合法動作都已經嘗試過）"""
        return len(self.untried_moves) == 0

    @property
    def is_terminal(self):
        """這個狀態是否已經是遊戲結束"""
        is_over, _ = self.state.get_gameover_result()
        return is_over

    def ucb1_score(self, c_param=1.41):
        """計算 UCB1 分數，平衡 Exploration 與 Exploitation"""
        if self.visits == 0:
            return float('inf') # 優先探索沒去過的
        
        # 公式：勝率 + 探索常數 * sqrt(ln(父節點訪問次數) / 自己訪問次數)
        win_rate = self.wins / self.visits
        exploration = c_param * math.sqrt(math.log(self.parent.visits) / self.visits)
        return win_rate + exploration