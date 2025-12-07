# Đặt ở đầu file (bạn cần đảm bảo các import sau đã tồn tại)
import copy
import time
from board import Board 
from constants import RED_PIECE, WHITE_PIECE
from random_agent import random_choice 
# Import hàm minimax_agent_move mà chúng ta đã xây dựng
from minimax_agent import minimax_agent_move 
from ml_agent import ml_agent_move


def simulate_game(agent_red, agent_white, max_moves=1000):
    """
    Giả lập một ván đấu giữa hai Agent.
    agent_red, agent_white: Các hàm chọn nước đi (minimax_agent_move hoặc random_choice).
    """
    board = Board()
    current_player = RED_PIECE 
    
    # Gán Agent dựa trên màu sắc
    agents = {
        RED_PIECE: agent_red,
        WHITE_PIECE: agent_white
    }
    
    moves_count = 0 
    
    while moves_count < max_moves:
        winner = board.check_win()
        if winner == "DRAW":
            return None 
            
        if winner is not None:
            return winner
        
        # 1. Agent hiện tại chọn nước đi
        agent_func = agents[current_player]
        
        # Agent chọn nước đi (cần truyền màu sắc để Minimax biết nó là MAX hay MIN)
        # Cả hai hàm random_choice và minimax_agent_move đều có đầu vào: (board, color)
        move_info = agent_func(board, current_player) 
        
        # 2. Xử lý trường hợp Hết nước đi
        if move_info is None:
            # Nếu Agent không có nước đi, đối thủ thắng
            return WHITE_PIECE if current_player == RED_PIECE else RED_PIECE

        # 3. Thực hiện nước đi
        piece, new_r, new_c, skipped_pieces = move_info
        
        # Lấy đối tượng Piece từ Board để đảm bảo đó là đối tượng mới nhất (quan trọng cho Deep Copy)
        current_piece = board.get_piece(piece.row, piece.col)
        
        # Thực hiện di chuyển trên Board
        board.move(current_piece, new_r, new_c, skipped_pieces)
        
        # 4. Đổi lượt chơi
        current_player = WHITE_PIECE if current_player == RED_PIECE else RED_PIECE
        moves_count += 1
        
    # Hòa (vượt quá giới hạn nước đi)
    return None





def run_minimax_vs_ml_test(num_games=1000):
    """
    Chạy mô phỏng Minimax Agent vs ML Agent.
    Minimax được gán cho Đỏ và ML cho Trắng luân phiên.
    """
    
    minimax_wins = 0
    ml_wins = 0
    draws = 0
    
    print(f"\n--- Starting simulate {num_games} game: Minimax vs ML ---")
    
    start_time = time.time()
    
    for i in range(1, num_games + 1):
        
        # Luân phiên vị trí:
        if i % 2 != 0:
            # Ván lẻ: Đỏ là Minimax, Trắng là ML
            agent_red = minimax_agent_move
            agent_white = ml_agent_move
            minimax_color = RED_PIECE
        else:
            # Ván chẵn: Trắng là Minimax, Đỏ là ML
            agent_red = ml_agent_move
            agent_white = minimax_agent_move
            minimax_color = WHITE_PIECE

        winner = simulate_game(agent_red, agent_white)
        
        if winner == minimax_color:
            minimax_wins += 1
        elif winner is not None:
            ml_wins += 1
        else:
            draws += 1
            
        print(f"\rGame {i}/{num_games} done. Minimax Win: {minimax_wins}, ML Win: {ml_wins}, Draw: {draws}, Minimax proportion: {minimax_wins / i * 100:.2f}%", end="")
        
    end_time = time.time()
    
    print("\n\n--- TOTAL ---")
    print(f"Total time: {end_time - start_time:.2f} seconds")
    print(f"Minimax win: {minimax_wins / num_games * 100:.2f}%")
    print(f"ML Win: {ml_wins / num_games * 100:.2f}%")
    print(f"Draw: {draws}")
    print("----------------------------")
    
if __name__ == '__main__':
    # Chạy thử nghiệm với Minimax vs ML
    run_minimax_vs_ml_test(100)