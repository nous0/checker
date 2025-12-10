# File: Q_Learning/q_learning_agent.py
import random
import copy
from constants import RED_PIECE, WHITE_PIECE

class QLearningAgent:
    def __init__(self, color, alpha=0.01, gamma=0.9, epsilon=0.2):
        self.color = color
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        
        # 4 Trọng số cơ bản: [Hơn Quân, Hơn Vua, Chiếm Giữa, Thủ Nhà]
        # Khởi tạo giá trị dương để khuyến khích nó làm ngay
        self.weights = [1.0, 5.0, 0.5, 0.5] 

    def get_features(self, board):
        red_pieces = board.get_all_pieces(RED_PIECE)
        white_pieces = board.get_all_pieces(WHITE_PIECE)
        
        # 1. Chênh lệch quân (Rất quan trọng khi đấu Random)
        f1 = len(red_pieces) - len(white_pieces)
        
        # 2. Chênh lệch Vua
        f2 = board.red_kings - board.white_kings
        
        # 3. Kiểm soát trung tâm
        red_c = sum(1 for p in red_pieces if 3 <= p.row <= 4 and 2 <= p.col <= 5)
        white_c = sum(1 for p in white_pieces if 3 <= p.row <= 4 and 2 <= p.col <= 5)
        f3 = red_c - white_c

        # 4. Phòng thủ hàng đáy
        red_d = sum(1 for p in red_pieces if p.row == 0)
        white_d = sum(1 for p in white_pieces if p.row == 7)
        f4 = red_d - white_d

        if self.color == RED_PIECE:
            return [f1, f2, f3, f4]
        else:
            return [-f1, -f2, -f3, -f4]

    def get_q_value(self, board):
        features = self.get_features(board)
        return sum(w * f for w, f in zip(self.weights, features))

    def choose_action(self, board):
        moves = board.get_all_possible_moves(self.color)
        if not moves: return None, None

        # Epsilon-Greedy
        if random.random() < self.epsilon:
            move_key = random.choice(list(moves.keys()))
            return (move_key + (moves[move_key],)), None

        best_val = float('-inf')
        best_move = None
        for mk, skipped in moves.items():
            temp = copy.deepcopy(board)
            p, r, c = mk
            temp.move(temp.get_piece(p.row, p.col), r, c, skipped)
            val = self.get_q_value(temp)
            if val > best_val:
                best_val = val
                best_move = (mk + (skipped,))
        return best_move, None

    def update_weights(self, reward, curr_board, next_board):
        features = self.get_features(curr_board)
        curr_q = self.get_q_value(curr_board)
        
        if next_board is None:
            target = reward
        else:
            target = reward + self.gamma * self.get_q_value(next_board)
            
        diff = target - curr_q
        for i in range(len(self.weights)):
            self.weights[i] += self.alpha * diff * features[i]
            
    def set_weights(self, w): self.weights = w