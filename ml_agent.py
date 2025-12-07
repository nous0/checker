# File: ml_agent.py
from ga_agent import ga_agent_move
from constants import RED_PIECE

# Bộ trọng số đã học được từ Genetic Algorithm
# [0.7742243889571614, 3.8759390610812865, 0.8066553969466381] v1.0
# [0.7218862760310623, 1.479317686355127, 0.3422253670632448] v2.0
LEARNED_WEIGHTS = [0.9730143938347775, 3.529990310452499, 0.7906896235604485] # <-- Thay số bạn chạy được vào đây

def ml_agent_move(board, player_color):
    """
    Hàm này dùng để đấu với Random Agent theo yêu cầu đề bài.
    """
    # Gọi hàm Minimax nhưng với trọng số đã tối ưu
    move_info = ga_agent_move(board, player_color, LEARNED_WEIGHTS)
    
    if move_info:
        return move_info
    else:
        return None