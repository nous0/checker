# Trong file random_agent.py (hoặc main.py)
import random
from board import Board

board = Board()


def random_choice(board, color):
    """
    Random Agent chọn một nước đi ngẫu nhiên.
    Trả về: (piece_object, new_row, new_col, skipped_pieces)
    """
    
    # 1. Lấy tất cả nước đi hợp lệ cho người chơi hiện tại
    all_possible_moves = board.get_all_possible_moves(color)
    
    # Nếu không còn nước đi nào, trả về None (Stalemate)
    if not all_possible_moves:
        return None 
    
    # 2. Chọn ngẫu nhiên một nước đi từ danh sách keys (quân cờ, vị trí đích)
    move_keys = list(all_possible_moves.keys())
    
    # Chọn ngẫu nhiên một key (quân cờ, new_r, new_c)
    chosen_key = random.choice(move_keys) 
    
    # 3. Trích xuất thông tin
    piece, new_r, new_c = chosen_key
    skipped_pieces = all_possible_moves[chosen_key]
    
    # 4. Trả về thông tin đầy đủ để thực hiện nước đi
    return piece, new_r, new_c, skipped_pieces