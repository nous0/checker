# -*- coding: utf-8 -*-

import constants
from piece import Piece


class Board:
    def __init__(self):
        # Khởi tạo bàn cờ 8x8 với các ô trống (EMPTY)
        self.board = [[constants.EMPTY for _ in range(constants.COLS)] for _ in range(constants.ROWS)]
        self.red_left = 12  # Số quân Đỏ còn lại
        self.white_left = 12 # Số quân Trắng còn lại
        self.red_kings = 0   # Số quân Vua Đỏ
        self.white_kings = 0 # Số quân Vua Trắng
        self.no_capture_moves = 0 # Đếm số nước đi không ăn để xử lý hòa
        self.setup_board()

    def setup_board(self):
        """Khởi tạo 12 quân cờ cho mỗi bên ở 3 hàng đầu tiên."""
        for r in range(constants.ROWS):
            for c in range(constants.COLS):
                # Quân Đỏ ở 3 hàng đầu tiên
                if r < 3:
                    if (r + c) % 2 == 1: # Chỉ đặt quân trên ô màu đen
                        self.board[r][c] = Piece(r, c, constants.RED_PIECE)
                # Quân Trắng ở 3 hàng cuối cùng
                elif r > 4:
                    if (r + c) % 2 == 1: # Chỉ đặt quân trên ô màu đen
                        self.board[r][c] = Piece(r, c, constants.WHITE_PIECE)


    def get_piece(self, row, col):
        """Lấy quân cờ tại một vị trí cụ thể."""
        return self.board[row][col]
    
    
    def move(self, piece, new_row, new_col, skipped_pieces=None):
        """
        Di chuyển quân cờ đến vị trí mới và xử lý việc ăn/thăng cấp.
        skipped_pieces: Danh sách các quân cờ bị ăn (nếu có).
        """
        # 1. Hoán đổi vị trí trên mảng board
        self.board[piece.row][piece.col] = constants.EMPTY
        self.board[new_row][new_col] = piece

        # 2. Cập nhật vị trí của quân cờ
        piece.move(new_row, new_col)

        # 3. Xử lý việc ăn quân
        if skipped_pieces:
            self.no_capture_moves = 0
            
            for skipped_piece in skipped_pieces:
                # Xóa quân bị ăn khỏi bàn cờ
                self.board[skipped_piece.row][skipped_piece.col] = constants.EMPTY
                
                # Cập nhật số lượng quân còn lại
                # Kiểm tra xem quân bị ăn thuộc phe Đỏ hay Trắng
                if skipped_piece.color == constants.RED_PIECE or skipped_piece.color == constants.RED_KING:
                    self.red_left -= 1
                else:
                    self.white_left -= 1
        else:
            self.no_capture_moves += 1
            
        # 4. Xử lý việc thăng cấp thành Vua (King)
        # Kiểm tra phe dựa trên hằng số
        is_red_team = (piece.color == constants.RED_PIECE or piece.color == constants.RED_KING)
        is_white_team = (piece.color == constants.WHITE_PIECE or piece.color == constants.WHITE_KING)

        if (is_red_team and new_row == constants.ROWS - 1) or \
           (is_white_team and new_row == 0):
            if not piece.is_king: # Chỉ thăng cấp nếu chưa phải Vua
                piece.make_king()
                if is_red_team:
                    self.red_kings += 1
                else:
                    self.white_kings += 1
    
    def get_valid_moves(self, piece):
        """
        Trả về dictionary { (r, c): [list_of_skipped_pieces] }
        trong đó (r, c) là đích đến hợp lệ.
        """
        moves = {}
        
        # Hướng di chuyển: (hàng, cột). 
        if piece.color == constants.RED_PIECE or piece.color == constants.RED_KING:
            # Quân Đỏ đi xuống (row_start = 1)
            direction = 1 
        else: 
            # Quân Trắng đi lên (row_start = -1)
            direction = -1
            
        self._traverse_moves(piece.row, piece.col, piece.color, direction, piece.is_king, [], moves)
        
        # Xử lý quy tắc ăn bắt buộc
        has_jumps = any(skipped for skipped in moves.values())
        
        if has_jumps:
            return {
                move: skipped 
                for move, skipped in moves.items() 
                if skipped
            }
        
        return moves

    def _traverse_moves(self, r, c, piece_color, direction, is_king, skipped, moves):
        """
        Hàm hỗ trợ tìm kiếm đệ quy các nước đi (đặc biệt là chuỗi ăn).
        """
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)] 
        
        for dr, dc in directions:
            # 1. Xử lý Di chuyển Bình thường
            if not skipped:
                if not is_king and dr != direction:
                    continue
                
                new_r, new_c = r + dr, c + dc
                
                if 0 <= new_r < constants.ROWS and 0 <= new_c < constants.COLS and self.get_piece(new_r, new_c) == constants.EMPTY:
                    moves[(new_r, new_c)] = []
                    
            # 2. Xử lý Ăn (Jump)
            jumped_r, jumped_c = r + dr, c + dc
            dest_r, dest_c = r + 2*dr, c + 2*dc

            if 0 <= dest_r < constants.ROWS and 0 <= dest_c < constants.COLS and self.get_piece(dest_r, dest_c) == constants.EMPTY:
                
                jumped_piece = self.get_piece(jumped_r, jumped_c)
                
                if jumped_piece != constants.EMPTY:
                    # --- SỬA LỖI Ở ĐÂY ---
                    # Thay vì so sánh màu trực tiếp (!=), ta kiểm tra xem chúng có KHÁC PHE không.
                    
                    # Xác định phe của quân đang đi
                    current_is_red = (piece_color == constants.RED_PIECE or piece_color == constants.RED_KING)
                    
                    # Xác định phe của quân bị nhảy qua
                    jumped_is_red = (jumped_piece.color == constants.RED_PIECE or jumped_piece.color == constants.RED_KING)
                    
                    # Chỉ được ăn nếu KHÁC PHE (Một bên là Red, một bên không phải Red)
                    if current_is_red != jumped_is_red:
                        
                        if jumped_piece not in skipped:
                            current_skipped = skipped + [jumped_piece]
                            moves[(dest_r, dest_c)] = current_skipped
                            self._traverse_moves(dest_r, dest_c, piece_color, direction, is_king, current_skipped, moves)
    
    
    def get_all_possible_moves(self, color):
        """
        Tổng hợp tất cả nước đi hợp lệ cho người chơi 'color'.
        """
        all_moves = {}
        pieces = self.get_all_pieces(color) 
        
        has_jumps = False
        
        for piece in pieces:
            valid_moves_for_piece = self.get_valid_moves(piece) 
            
            for (new_r, new_c), skipped in valid_moves_for_piece.items():
                if skipped:
                    has_jumps = True
                all_moves[(piece, new_r, new_c)] = skipped

        if has_jumps:
            filtered_moves = {
                move_key: skipped_list 
                for move_key, skipped_list in all_moves.items() 
                if skipped_list 
            }
            return filtered_moves

        return all_moves
    
    
    def get_all_pieces(self, color):
        """Trả về danh sách tất cả các đối tượng Piece của một màu."""
        pieces = []
        target_colors = []
        
        # Xác định các loại quân thuộc phe 'color'
        if color == constants.RED_PIECE or color == constants.RED_KING:
            target_colors = [constants.RED_PIECE, constants.RED_KING]
        else: # WHITE
            target_colors = [constants.WHITE_PIECE, constants.WHITE_KING]

        for r in range(constants.ROWS):
            for c in range(constants.COLS):
                piece = self.board[r][c]
                # Kiểm tra nếu piece tồn tại và màu của nó nằm trong danh sách target
                if piece != constants.EMPTY and piece.color in target_colors:
                    pieces.append(piece)
        return pieces
    
    
    def check_win(self):
        """
        Kiểm tra xem trò chơi đã kết thúc chưa.
        """
        if self.no_capture_moves >= 40:
            return 'DRAW'
        
        if self.red_left <= 0:
            return constants.WHITE_PIECE
        
        if self.white_left <= 0:
            return constants.RED_PIECE

        # Kiểm tra Hết nước đi (Stalemate)
        red_pieces = self.get_all_pieces(constants.RED_PIECE)
        red_has_moves = any(self.get_valid_moves(piece) for piece in red_pieces)
        
        white_pieces = self.get_all_pieces(constants.WHITE_PIECE)
        white_has_moves = any(self.get_valid_moves(piece) for piece in white_pieces)
        
        if not red_has_moves:
            return constants.WHITE_PIECE
        
        if not white_has_moves:
            return constants.RED_PIECE
            
        return None