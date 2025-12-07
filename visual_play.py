import pygame
import time
from constants import RED_PIECE, WHITE_PIECE, ROWS, COLS, EMPTY, SQUARE_SIZE 

# --- IMPORT AGENT ---
from board import Board 
from random_agent import random_choice 
# Cần có file này với hàm minimax_agent_move
from minimax_agent import minimax_agent_move 
from ml_agent import ml_agent_move
from game_gui import update_game,WIDTH, HEIGHT


from check_state import check_state

pygame.init()


WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))


# ------------------------------------------------------------------
# --- THIẾT LẬP AGENT ĐỐI KHÁNG ---
# ------------------------------------------------------------------

# Thay đổi các biến này để chọn kịch bản đối kháng:
# CÁC TÙY CHỌN: random_choice, minimax_agent_move, ml_agent_move
AGENT_RED_TURN = ml_agent_move  
AGENT_WHITE_TURN = minimax_agent_move    

# Độ trễ giữa các nước đi để quan sát (giây)
DELAY_TIME = 0.1

def main():
    board = Board()
    run = True
    clock = pygame.time.Clock()
    
    current_player = RED_PIECE
    
    # Ánh xạ màu sắc sang Agent đã chọn
    agents = {
        RED_PIECE: AGENT_RED_TURN,
        WHITE_PIECE: AGENT_WHITE_TURN
    }
    
    # Tên Agent cho tiêu đề và thông báo
    agent_names = {
        ml_agent_move: "ML Agent",
        minimax_agent_move: "Minimax",
        random_choice: "Random Agent"
    }

    title = f"{agent_names[AGENT_RED_TURN]} (Red) vs {agent_names[AGENT_WHITE_TURN]} (White)"
    pygame.display.set_caption(title)
    print(f"--- Game Start: {title} ---")

    while run:
        clock.tick(60) 
        
        # 1. Kiểm tra thắng/thua
        winner = board.check_win()
        if winner is not None:
            if winner == "DRAW":
                print("--- GAME OVER ---")
                print("RESULT: DRAW (Hòa do 40 nước không ăn quân)!")
            else:
                # Trường hợp có người THẮNG
                winner_name = agent_names[agents[winner]]
                print(f"--- GAME OVER ---")
                print(f"WINNER: {winner_name} ({'Red' if winner == RED_PIECE else 'White'})")
            
            run = False
            # time.sleep(2) # Có thể mở lại nếu muốn dừng màn hình
            break
        
        # 2. Xử lý sự kiện (Đóng cửa sổ)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
        
        # Nếu đã thoát do QUIT event, break khỏi vòng lặp while
        if not run:
            break

        # 3. Lượt chơi của Agent
        
        # Lấy hàm Agent hiện tại
        current_agent_func = agents[current_player]
        
        # Agent chọn nước đi (minimax_agent_move hoặc random_choice)
        move_info = current_agent_func(board, current_player)
        
        if move_info:
            piece, new_r, new_c, skipped_pieces = move_info
            
            # --- TRỰC QUAN HÓA: BẬT DẤU HIỆU CHỌN ---
            # Lấy đối tượng Piece từ board để đảm bảo nó không phải bản sao
            piece_to_select = board.get_piece(piece.row, piece.col)
            piece_to_select.set_selected(True)
            update_game(WINDOW, board) 
            time.sleep(DELAY_TIME)
            
            
            # Thực hiện nước đi trên Board
            board.move(piece_to_select, new_r, new_c, skipped_pieces)
            
            # --- TRỰC QUAN HÓA: TẮT DẤU HIỆU CHỌN ---
            # Sau khi di chuyển, piece_to_select nằm ở vị trí mới
            piece_to_select.set_selected(False) 
            
            
            # Thông báo
            color_name = "Red" if current_player == RED_PIECE else "White"
            agent_name = agent_names[current_agent_func]
            print(f"Turn {color_name} ({agent_name}): Piece {piece_to_select} move to ({new_r}, {new_c}). take: {len(skipped_pieces)} piece.")
            
            # Đổi lượt chơi 
            current_player = WHITE_PIECE if current_player == RED_PIECE else RED_PIECE
        else:
            # Nếu Agent không có nước đi (Stalemate), check_win đã xử lý
            pass

        # 4. Cập nhật giao diện (vẽ trạng thái cuối cùng sau nước đi)
        update_game(WINDOW, board)
        
        # Thêm độ trễ để quan sát rõ hơn
        if run:
            time.sleep(DELAY_TIME)


    pygame.quit() 

if __name__ == '__main__':
    main()