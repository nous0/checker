
from constants import RED_PIECE, WHITE_PIECE, RED_KING, WHITE_KING, ROWS
import math # Dùng cho trường hợp Vô cực

# Trọng số
W_PIECE = 1.0  # Giá trị quân thường
W_KING = 2.5   # Giá trị quân Vua
W_ADVANCE = 0.2 # Trọng số cho vị trí tiến lên

def evaluate_board(board):
    """
    Đánh giá trạng thái bàn cờ từ góc nhìn của người chơi Đỏ (RED_PIECE).
    Điểm dương là có lợi cho Đỏ, điểm âm là có lợi cho Trắng.
    """
    # 1. Kiểm tra trạng thái thắng/thua (Ưu tiên cao nhất)
    winner = board.check_win()
    if winner == RED_PIECE:
        # Nếu Đỏ thắng, trả về điểm VÔ CỰC 
        return float('inf') 
    elif winner == WHITE_PIECE:
        # Nếu Trắng thắng, trả về điểm ÂM VÔ CỰC 
        return float('-inf') 

    # 2. Đánh giá dựa trên giá trị quân cờ và vị trí
    score = 0.0
    
    # Lấy tất cả quân cờ trên bàn
    red_pieces = board.get_all_pieces(RED_PIECE)
    white_pieces = board.get_all_pieces(WHITE_PIECE)
    
    # A. Đánh giá Quân Đỏ
    for piece in red_pieces:
        # Cộng điểm theo giá trị quân cờ
        score += W_PIECE
        if piece.is_king:
            score += W_KING - W_PIECE # Chỉ cộng thêm phần chênh lệch
        
        # Cộng điểm VỊ TRÍ (quân cờ càng gần hàng 7 càng có giá trị)
        # Hàng 7 là hàng thăng cấp (ROWS - 1)
        # piece.row là từ 0 -> 7
        score += piece.row * W_ADVANCE 

    # B. Đánh giá Quân Trắng
    for piece in white_pieces:
        # Trừ điểm theo giá trị quân cờ
        score -= W_PIECE
        if piece.is_king:
            score -= W_KING - W_PIECE # Chỉ trừ thêm phần chênh lệch
            
        # Trừ điểm VỊ TRÍ (quân cờ càng gần hàng 0 càng có giá trị)
        # Hàng 0 là hàng thăng cấp
        # (ROWS - 1) - piece.row sẽ cho giá trị cao khi piece.row nhỏ
        score -= (ROWS - 1 - piece.row) * W_ADVANCE 

    return score





import copy

def minimax(board, depth, alpha, beta, maximizing_player, player_color):
    """
    Giải thuật Minimax đệ quy với cắt tỉa Alpha-Beta.

    board: Trạng thái bàn cờ hiện tại.
    depth: Độ sâu tìm kiếm còn lại.
    alpha: Giá trị tối thiểu tốt nhất mà Max player đã tìm thấy.
    beta: Giá trị tối đa tốt nhất mà Min player đã tìm thấy.
    maximizing_player: True nếu đang ở lượt chơi của Max (RED_PIECE).
    player_color: Màu sắc của Agent (RED_PIECE hoặc WHITE_PIECE).
    """

    # 1. Điều kiện Dừng Đệ quy
    # Nếu đạt đến độ sâu mong muốn HOẶC trò chơi đã kết thúc
    if depth == 0 or board.check_win() is not None:
        # Trả về giá trị đánh giá của trạng thái bàn cờ, không có nước đi
        return evaluate_board(board), None

    # 2. Sinh tất cả nước đi hợp lệ cho người chơi hiện tại
    # Lưu ý: Nếu Minimax chơi cho Đỏ, thì lượt của Max là Đỏ, lượt của Min là Trắng.
    current_player_color = RED_PIECE if maximizing_player else WHITE_PIECE
    all_possible_moves = board.get_all_possible_moves(current_player_color)
    
    # Nếu không còn nước đi nào (Stalemate), trả về kết quả
    if not all_possible_moves:
        return evaluate_board(board), None

    # 3. Quá trình tìm kiếm (Maximizing Player - RED)
    if maximizing_player:
        max_eval = float('-inf')
        best_move = None
        
        for move_key, skipped_pieces in all_possible_moves.items():
            
            # A. Giả lập nước đi
            # Tạo bản sao sâu để thay đổi trạng thái
            new_board = copy.deepcopy(board) 
            piece, new_r, new_c = move_key
            
            # Lấy đối tượng Piece từ bản sao
            temp_piece = new_board.get_piece(piece.row, piece.col)
            
            # Thực hiện nước đi trên bản sao
            new_board.move(temp_piece, new_r, new_c, skipped_pieces)
            
            # B. Gọi đệ quy cho lượt của Min
            # maximizing_player = False
            evaluation, _ = minimax(new_board, depth - 1, alpha, beta, False, player_color)
            
            # C. Cập nhật Max và Alpha
            if evaluation > max_eval:
                max_eval = evaluation
                best_move = move_key + (skipped_pieces,) # Lưu trữ (piece, new_r, new_c, skipped)
                
            alpha = max(alpha, max_eval)
            
            # D. Cắt tỉa Beta
            if beta <= alpha:
                break
                
        return max_eval, best_move

    # 4. Quá trình tìm kiếm (Minimizing Player - WHITE)
    else: # minimizing_player
        min_eval = float('inf')
        best_move = None
        
        for move_key, skipped_pieces in all_possible_moves.items():
            
            # A. Giả lập nước đi
            new_board = copy.deepcopy(board)
            piece, new_r, new_c = move_key
            temp_piece = new_board.get_piece(piece.row, piece.col)
            new_board.move(temp_piece, new_r, new_c, skipped_pieces)
            
            # B. Gọi đệ quy cho lượt của Max
            # maximizing_player = True
            evaluation, _ = minimax(new_board, depth - 1, alpha, beta, True, player_color)
            
            # C. Cập nhật Min và Beta
            if evaluation < min_eval:
                min_eval = evaluation
                best_move = move_key + (skipped_pieces,)
                
            beta = min(beta, min_eval)
            
            # D. Cắt tỉa Alpha
            if beta <= alpha:
                break
                
        return min_eval, best_move
    
    
    
    


# Độ sâu tìm kiếm mặc định 
SEARCH_DEPTH = 3 

def minimax_agent_move(board, player_color):
    """
    Hàm giao tiếp với vòng lặp game, gọi Minimax để chọn nước đi.
    """
    # Nếu Agent là Đỏ, nó là Maximizing Player (True).
    is_max_player = (player_color == RED_PIECE) 
    
    # Khởi tạo alpha = -inf, beta = +inf
    _, best_move = minimax(board, SEARCH_DEPTH, float('-inf'), float('inf'), is_max_player, player_color)
    
    if best_move:
        # best_move là tuple: (piece, new_r, new_c, skipped_pieces)
        return best_move
    else:
        return None # Không tìm thấy nước đi (Stalemate)
    
    
