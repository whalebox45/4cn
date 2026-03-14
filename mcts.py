import random
from mcts_node import MCTSNode

from tqdm import tqdm



def mcts_search(root_state, iterations=1000):
    root = MCTSNode(state=root_state)

    for _ in range(iterations):
        node = root

        # 1. SELECTION
        while node.is_fully_expanded and not node.is_terminal:
            node = max(node.children, key=lambda n: n.ucb1_score())

        # 2. EXPANSION
        if not node.is_terminal:
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)
            new_state = node.state.drop_piece(move)
            child = MCTSNode(state=new_state, parent=node, move=move)
            node.children.append(child)
            node = child

        # 3. SIMULATION (Rollout)
        winner = rollout(node.state)

        # 4. BACKPROPAGATION
        temp_node = node
        while temp_node is not None:
            temp_node.visits += 1
             
            # 這是最簡單也最穩標的方法：
            if winner == 0:
                temp_node.wins += 0.5 # 平手
            elif temp_node.parent and winner == temp_node.parent.state.turn:
                # 如果贏家是「走這一步的人」（父節點的 turn）
                temp_node.wins += 1
                
            temp_node = temp_node.parent

    # root.children 為空時（初始狀態就是終局）回傳隨機合法動作
    if not root.children:
        return random.choice(root_state.get_legal_moves())
    return max(root.children, key=lambda n: n.visits).move

def rollout(state):
    """隨機模擬到遊戲結束，回傳贏家"""
    curr = state
    while True:
        is_over, winner = curr.get_gameover_result()
        if is_over:
            return winner
        curr = curr.drop_piece(random.choice(curr.get_legal_moves()))

def mcts_search_with_stats(root_state, iterations=1000, with_progress_bar=False):
    root = MCTSNode(state=root_state)

    if with_progress_bar:
        iterator = tqdm(range(iterations), desc="AI is thinking possible endings like Dr. Strange", unit="sim")
    else:
        iterator = range(iterations)

    for _ in iterator:
        node = root

        # 1. SELECTION
        while node.is_fully_expanded and not node.is_terminal:
            node = max(node.children, key=lambda n: n.ucb1_score())

        # 2. EXPANSION
        if not node.is_terminal:
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)
            new_state = node.state.drop_piece(move)
            child = MCTSNode(state=new_state, parent=node, move=move)
            node.children.append(child)
            node = child

        # 3. SIMULATION (Rollout)
        winner = rollout(node.state)

        # 4. BACKPROPAGATION
        temp_node = node
        while temp_node is not None:
            temp_node.visits += 1
            
            if winner == 0:
                temp_node.wins += 0.5 # 平手
            elif temp_node.parent and winner == temp_node.parent.state.turn:
                temp_node.wins += 1
                
            temp_node = temp_node.parent

    if not root.children:
        return random.choice(root_state.get_legal_moves()), 0.0
    
    best_child = max(root.children, key=lambda n: n.visits)
    ai_win_rate = best_child.wins / best_child.visits if best_child.visits > 0 else 0.0
    return best_child.move, ai_win_rate

def get_trash_talk(ai_win_rate):
    if ai_win_rate > 0.8:
        return "Git gud, human!"
    elif ai_win_rate > 0.6:
        return "You're not gonna win this one lolz."
    elif ai_win_rate > 0.4:
        return "Hmm, nice try, human. But you still sweatin' a bit, huh?"
    else:
        return "Not bad, eh? Try beat me, I dare ya!"