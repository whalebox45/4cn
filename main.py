from connect_four_state import ConnectFourState

# from mcts import mcts_search  # 加上這行
from mcts import mcts_search_with_stats, get_trash_talk
import sys

ITERATIONS = 1000

for arg in sys.argv[1:]:
    if arg == "--iterations":
        try:
            ITERATIONS = int(sys.argv[sys.argv.index(arg) + 1])
            print(f"Custom MCTS iterations set to {ITERATIONS}")
        except (IndexError, ValueError):
            print("Please provide a valid number after --iterations. Using default:", ITERATIONS)


if __name__ == "__main__":

    STATS_MODE = False
    TRASHTALK_MODE = False
    PROGRESS_BAR_MODE = False
    for arg in sys.argv[1:]:
        if arg == "--stats":
            STATS_MODE = True
            print("Running in stats mode with MCTS iterations =", ITERATIONS)
        elif arg == "--trashtalk":
            TRASHTALK_MODE = True
            print("Enable trash talk mode! AI will taunt you based on its win rate estimation.")
        elif arg == "--progressbar":
            PROGRESS_BAR_MODE = True
            print("Progress bar enabled for MCTS iterations.")
    
    
    print("Hi, welcome to Connect Four!")

    print("You wanna play first? (y/n)")
    state = ConnectFourState() # default turn=1, human goes first
    while True:
        first = input().lower()
        if first in ['y', 'yes']:
            break
        elif first in ['n', 'no']:
            state = ConnectFourState(turn=2) # AI goes first
            break
        else:
            print("Dude, just type 'y' or 'n'.")

    print("Enter the column number (1-7) to drop your piece.")



    while True:
        print(state)
        
        is_over, winner = state.get_gameover_result()
        if is_over:
            if winner == 0:
                print("It's a draw!")
            else:
                print(f"Player {winner} wins!")
            break
        if state.turn == 1:
            # Human player's turn
            while True:
                try:
                    col = int(input("Your move (1-7): ")) - 1
                    if col in state.get_legal_moves():
                        state = state.drop_piece(col)
                        break
                    else:
                        print("Invalid move. Try again.")
                except ValueError:
                    print("Please enter a valid column number.")
        else:
            print("AI is thinking...")
            # AI player's turn (using MCTS)
            col, ai_win_rate = mcts_search_with_stats(state, iterations=ITERATIONS, with_progress_bar=PROGRESS_BAR_MODE)

            if STATS_MODE:
                print(f"AI chooses column {col + 1} with estimated win rate {ai_win_rate:.2%}") 
            
            if TRASHTALK_MODE:
                print(get_trash_talk(ai_win_rate))
            state = state.drop_piece(col)