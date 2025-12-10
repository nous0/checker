# File: ml_agent.py
import sys
import os

# --- Q-Learning Section ---
# Add path to Q_Learning folder
sys.path.append(os.path.join(os.path.dirname(__file__), 'Q_Learning'))

try:
    from Q_Learning.q_learning_agent import QLearningAgent
    # Trained weights: [piece_diff, king_diff]
    TRAINED_WEIGHTS = [7.84, -3.13, -16.14, 13.4]
    USING_Q_LEARNING = True
except ImportError:
    print("Q-Learning not found, using GA fallback...")
    USING_Q_LEARNING = False

# --- Genetic Algorithm (Fallback) ---
from ga_agent import ga_agent_move
GA_WEIGHTS = [0.973, 3.530, 0.790]


def ml_agent_move(board, player_color):
    """
    Main decision function: use Q-Learning if available, else fallback to GA.
    """

    if USING_Q_LEARNING:
        # Create agent (epsilon=0 → no exploration in real matches)
        agent = QLearningAgent(player_color, epsilon=0.0)
        agent.set_weights(TRAINED_WEIGHTS)
        
        # Choose move
        move_info, _ = agent.choose_action(board)
        return move_info

    else:
        # Fallback: GA-based agent
        return ga_agent_move(board, player_color, GA_WEIGHTS)
