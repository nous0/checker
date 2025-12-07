import constants
import pygame
RADIUS = int(constants.SQUARE_SIZE / 2 * 0.8)



class Piece:
    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color  # RED_PIECE, WHITE_PIECE, RED_KING, WHITE_KING
        self.is_king = (color == constants.RED_KING or color == constants.WHITE_KING)
        self.selected = False  
    
    
    def set_selected(self, is_selected):
        """Đặt trạng thái chọn/bỏ chọn cho quân cờ."""
        self.selected = is_selected    
        
    def make_king(self):
        # Thăng cấp quân thường thành Vua
        if self.color == constants.RED_PIECE:
            self.color = constants.RED_KING
        elif self.color == constants.WHITE_PIECE:
            self.color = constants.WHITE_KING
        self.is_king = True

    def move(self, row, col):
        # Cập nhật vị trí
        self.row = row
        self.col = col

    def __repr__(self):
        # Biểu diễn dễ đọc
        if self.color == constants.RED_KING:
            return 'RK'
        elif self.color == constants.WHITE_KING:
            return 'WK'
        elif self.color == constants.RED_PIECE:
            return 'R'
        elif self.color == constants.WHITE_PIECE:
            return 'W'
        return ' '
    
    
    
    def draw(self, window):
        """Vẽ quân cờ, thêm viền nổi bật nếu đang được chọn."""
        
        x = self.col * constants.SQUARE_SIZE + constants.SQUARE_SIZE // 2
        y = self.row * constants.SQUARE_SIZE + constants.SQUARE_SIZE // 2
        
        # 1. Định nghĩa Màu Viền
        if self.selected:
            # Màu nổi bật khi được chọn (ví dụ: Xanh Lam)
            border_color = (0, 0, 255) 
            border_radius = RADIUS + 4 # Viền dày hơn
            border_width = 3           # Chiều rộng viền
        else:
            # Viền mặc định (Đen)
            border_color = (0, 0, 0)
            border_radius = RADIUS + 2
            border_width = 1
        
        # 2. Chọn màu sắc bên trong quân cờ
        inner_color = (139, 0, 0) if (self.color == constants.RED_PIECE or self.color == constants.RED_KING) else (255, 222, 190) 

        # 3. Vẽ Viền (nổi bật hoặc mặc định)
        pygame.draw.circle(window, border_color, (x, y), border_radius, border_width) 
        
        # 4. Vẽ Ruột Quân cờ
        pygame.draw.circle(window, inner_color, (x, y), RADIUS)
        
        # 5. Ký hiệu Vua (King)
        if self.is_king:
            # ... (Logic vẽ ký hiệu Vua)
            king_color = (255, 215, 0) 
            pygame.draw.circle(window, king_color, (x, y), int(RADIUS * 0.4)) 
            pygame.draw.circle(window, (0, 0, 0), (x, y), int(RADIUS * 0.4) + 1, 1)