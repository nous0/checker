import pygame
from constants import ROWS, COLS, SQUARE_SIZE, RED, WHITE, RED_KING, WHITE_KING, EMPTY

pygame.init()

# Kích thước Cửa sổ

WIDTH = COLS * SQUARE_SIZE
HEIGHT = ROWS * SQUARE_SIZE
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Checkers Minimax Agent')

# Màu sắc (dùng cho bàn cờ)
COLOR_LIGHT = (238, 238, 210) 
COLOR_DARK = (139, 69, 19)



def draw_squares(window):
    """Vẽ bàn cờ với ô tối và ô sáng xen kẽ."""
    window.fill(COLOR_LIGHT) # Tô màu nền cho các ô sáng
    for row in range(ROWS):
        for col in range(row % 2, COLS, 2): # Bắt đầu từ 0 hoặc 1, bước nhảy 2
            # Vẽ các ô màu tối
            pygame.draw.rect(window, COLOR_DARK, 
                             (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
            


def update_game(window, board):
    """Vẽ toàn bộ trạng thái game: bàn cờ và tất cả quân cờ."""
    # 1. Vẽ bàn cờ
    draw_squares(window) 
    
    # 2. Duyệt qua mảng board và vẽ từng quân cờ
    for row in range(ROWS):
        for col in range(COLS):
            piece = board.get_piece(row, col)
            if piece != EMPTY:
                piece.draw(window) # Gọi phương thức draw() của Piece
                
    pygame.display.update()
            
