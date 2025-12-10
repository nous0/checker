# File: Q_Learning/train_q_learning.py
import sys
import os
import copy

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from board import Board
from constants import RED_PIECE, WHITE_PIECE
from Q_Learning.q_learning_agent import QLearningAgent
from random_agent import random_choice

def calculate_shaped_reward(prev_board, curr_board, my_color):
    if prev_board is None: return 0
    
    my_pieces_prev = len(prev_board.get_all_pieces(my_color))
    my_pieces_curr = len(curr_board.get_all_pieces(my_color))
    
    opp_color = WHITE_PIECE if my_color == RED_PIECE else RED_PIECE
    opp_pieces_prev = len(prev_board.get_all_pieces(opp_color))
    opp_pieces_curr = len(curr_board.get_all_pieces(opp_color))
    
    my_kings_prev = prev_board.red_kings if my_color == RED_PIECE else prev_board.white_kings
    my_kings_curr = curr_board.red_kings if my_color == RED_PIECE else curr_board.white_kings

    reward = 0
    
    # rw
    if opp_pieces_curr < opp_pieces_prev:
        reward += 20 * (opp_pieces_prev - opp_pieces_curr)
        
    # penalty
    if my_pieces_curr < my_pieces_prev:
        reward -= 20 * (my_pieces_prev - my_pieces_curr)
        
    # rw
    if my_kings_curr > my_kings_prev:
        reward += 30
        
    return reward

def train(episodes=2000):

    agent = QLearningAgent(RED_PIECE, epsilon=0.5)
    print("--- TRAINING (MODE: 4 FEATURES vs RANDOM) ---")
    
    wins = 0 
    
    for episode in range(1, episodes + 1):
        board = Board()
        turn = RED_PIECE
        prev_board_snapshot = None
        
        done = False
        moves = 0
        
        while not done and moves < 200:
            winner = board.check_win()
            if winner is not None:
                if winner == RED_PIECE: 
                    agent.update_weights(100, prev_board_snapshot, None)
                    wins += 1
                elif winner == WHITE_PIECE: 
                    agent.update_weights(-100, prev_board_snapshot, None)
                break
            
            current_board_snapshot = copy.deepcopy(board)
            
            if turn == RED_PIECE:
                move_info, _ = agent.choose_action(board)
                
                if move_info:
                    p, r, c, skip = move_info
                    board.move(board.get_piece(p.row, p.col), r, c, skip)
                    
                    if prev_board_snapshot:
                        immediate_reward = calculate_shaped_reward(prev_board_snapshot, current_board_snapshot, RED_PIECE)
                        agent.update_weights(immediate_reward, prev_board_snapshot, current_board_snapshot)
                        
                    prev_board_snapshot = current_board_snapshot
                else:
                    agent.update_weights(-100, prev_board_snapshot, None)
                    done = True

            else:
                # Random Agent
                move = random_choice(board, WHITE_PIECE)
                if move:
                    p, r, c, skip = move
                    board.move(board.get_piece(p.row, p.col), r, c, skip)
                else:
                    agent.update_weights(100, prev_board_snapshot, None)
                    wins += 1
                    done = True

            turn = WHITE_PIECE if turn == RED_PIECE else RED_PIECE
            moves += 1
            

        if episode % 100 == 0:
            agent.epsilon = max(0.01, agent.epsilon * 0.95)
   
            print(f"Episode {episode}: Win Rate={wins}% (Wins: {wins}/100). Weights={[round(w,2) for w in agent.weights]}")
            wins = 0 # Reset
    return agent.weights

if __name__ == "__main__":
    final_w = train(episodes=50000)
    print("\nFINAL WEIGHTS:", final_w)
