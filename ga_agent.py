# File: ga_agent.py
import copy
from constants import RED_PIECE, WHITE_PIECE, ROWS

# Hàm đánh giá linh động (nhận weights làm tham số)
def evaluate_board_dynamic(board, weights):
    """
    weights: list [w_piece, w_king, w_advance]
    """
    w_piece, w_king, w_advance = weights
    
    winner = board.check_win()
    if winner == RED_PIECE: return float('inf')
    if winner == WHITE_PIECE: return float('-inf')

    score = 0.0
    red_pieces = board.get_all_pieces(RED_PIECE)
    white_pieces = board.get_all_pieces(WHITE_PIECE)

    # Tính điểm cho Đỏ
    for piece in red_pieces:
        score += w_piece
        if piece.is_king: score += w_king
        score += piece.row * w_advance

    # Trừ điểm cho Trắng
    for piece in white_pieces:
        score -= w_piece
        if piece.is_king: score -= w_king
        score -= (ROWS - 1 - piece.row) * w_advance

    return score

def minimax_dynamic(board, depth, alpha, beta, maximizing_player, player_color, weights):
    if depth == 0 or board.check_win() is not None:
        return evaluate_board_dynamic(board, weights), None

    current_player_color = RED_PIECE if maximizing_player else WHITE_PIECE
    all_possible_moves = board.get_all_possible_moves(current_player_color)
    
    if not all_possible_moves:
        return evaluate_board_dynamic(board, weights), None

    if maximizing_player:
        max_eval = float('-inf')
        best_move = None
        for move_key, skipped in all_possible_moves.items():
            new_board = copy.deepcopy(board)
            piece, new_r, new_c = move_key
            new_board.move(new_board.get_piece(piece.row, piece.col), new_r, new_c, skipped)
            
            evaluation, _ = minimax_dynamic(new_board, depth - 1, alpha, beta, False, player_color, weights)
            
            if evaluation > max_eval:
                max_eval = evaluation
                best_move = move_key + (skipped,)
            alpha = max(alpha, max_eval)
            if beta <= alpha: break
        return max_eval, best_move
    else:
        min_eval = float('inf')
        best_move = None
        for move_key, skipped in all_possible_moves.items():
            new_board = copy.deepcopy(board)
            piece, new_r, new_c = move_key
            new_board.move(new_board.get_piece(piece.row, piece.col), new_r, new_c, skipped)
            
            evaluation, _ = minimax_dynamic(new_board, depth - 1, alpha, beta, True, player_color, weights)
            
            if evaluation < min_eval:
                min_eval = evaluation
                best_move = move_key + (skipped,)
            beta = min(beta, min_eval)
            if beta <= alpha: break
        return min_eval, best_move

# Wrapper để gọi từ bên ngoài
def ga_agent_move(board, player_color, weights):
    # Lưu ý: Khi train, giảm depth xuống 2 để chạy cho nhanh
    # Khi thi đấu thật thì tăng lên 3 hoặc 4
    depth = 4
    is_max = (player_color == RED_PIECE)
    _, move = minimax_dynamic(board, depth, float('-inf'), float('inf'), is_max, player_color, weights)
    return move