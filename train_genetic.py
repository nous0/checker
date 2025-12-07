# File: train_genetic.py
import random
import copy
from board import Board
from constants import RED_PIECE, WHITE_PIECE
from random_agent import random_choice
from ga_agent import ga_agent_move

# CẤU HÌNH GA
POPULATION_SIZE = 10     # Số lượng cá thể (để thấp cho nhanh)
GENERATIONS = 5          # Số đời
GAMES_PER_INDIVIDUAL = 3 # Mỗi con đấu 3 ván với Random để test
MUTATION_RATE = 0.2      # Tỷ lệ đột biến

def generate_random_genome():
    # Sinh ngẫu nhiên trọng số trong khoảng [0.0, 5.0]
    return [random.uniform(0.5, 3.0), random.uniform(1.0, 5.0), random.uniform(0.0, 1.0)]

def fitness(weights):
    """
    Đánh giá độ tốt của bộ weights bằng cách đấu với Random Agent.
    """
    wins = 0
    draws = 0
    losses = 0
    
    # Đấu n ván với Random
    for _ in range(GAMES_PER_INDIVIDUAL):
        # Giả lập ván đấu (GA cầm quân Đỏ)
        board = Board()
        turn = RED_PIECE
        moves = 0
        while moves < 200: # Giới hạn số nước đi để tránh lặp vô tận
            win = board.check_win()
            if win == RED_PIECE:
                wins += 1; break
            elif win == WHITE_PIECE:
                losses += 1; break
                
            if turn == RED_PIECE:
                # GA Agent đi
                move = ga_agent_move(board, RED_PIECE, weights)
            else:
                # Random Agent đi
                move = random_choice(board, WHITE_PIECE)
                
            if move is None: # Hết nước đi
                if turn == RED_PIECE: losses += 1
                else: wins += 1
                break
                
            p, r, c, skipped = move
            board.move(board.get_piece(p.row, p.col), r, c, skipped)
            turn = WHITE_PIECE if turn == RED_PIECE else RED_PIECE
            moves += 1
        else:
            draws += 1 # Hết lượt mà chưa ai thắng

    # Công thức tính điểm Fitness
    # Thắng được thưởng lớn, thua bị phạt nặng
    score = (wins * 10) + (draws * 1) - (losses * 5)
    return score

def crossover(parent1, parent2):
    """Lai ghép 2 cha mẹ tạo ra con"""
    # Lấy điểm cắt ngẫu nhiên
    idx = random.randint(1, len(parent1) - 1)
    child = parent1[:idx] + parent2[idx:]
    return child

def mutate(genome):
    """Đột biến gen"""
    for i in range(len(genome)):
        if random.random() < MUTATION_RATE:
            # Cộng/trừ một lượng nhỏ ngẫu nhiên
            genome[i] += random.uniform(-0.5, 0.5)
            # Đảm bảo trọng số không âm (tùy luật chơi, thường trọng số nên dương)
            genome[i] = max(0.0, genome[i]) 
    return genome

def run_evolution():
    # 1. Khởi tạo quần thể ban đầu
    population = [generate_random_genome() for _ in range(POPULATION_SIZE)]
    
    for gen in range(GENERATIONS):
        print(f"\n--- Generation {gen + 1} ---")
        
        # 2. Đánh giá Fitness
        scores = []
        for i, genome in enumerate(population):
            f_score = fitness(genome)
            scores.append((f_score, genome))
            print(f"Indiv {i}: weights={['%.2f'%x for x in genome]}, score={f_score}")
            
        # Sắp xếp từ cao xuống thấp
        scores.sort(key=lambda x: x[0], reverse=True)
        
        # In ra cá thể tốt nhất đời này
        best_score, best_genome = scores[0]
        print(f">>> Best of Gen {gen+1}: {['%.2f'%x for x in best_genome]} (Score: {best_score})")
        
        # Nếu đạt điểm tuyệt đối (thắng tất cả), có thể dừng sớm
        if best_score == GAMES_PER_INDIVIDUAL * 10:
            print("Found perfect candidate!")
            return best_genome

        # 3. Chọn lọc (Selection) - Lấy top 50%
        top_half = [genome for score, genome in scores[:POPULATION_SIZE//2]]
        
        # 4. Lai ghép & Đột biến để tạo thế hệ mới
        new_population = []
        while len(new_population) < POPULATION_SIZE:
            # Chọn ngẫu nhiên 2 bố mẹ từ top_half
            p1 = random.choice(top_half)
            p2 = random.choice(top_half)
            
            child = crossover(p1, p2)
            child = mutate(child)
            new_population.append(child)
            
        population = new_population

    return scores[0][1] # Trả về bộ weight tốt nhất của đời cuối cùng

if __name__ == "__main__":
    best_weights = run_evolution()
    print(f"\n\nFINAL BEST WEIGHTS: {best_weights}")
    print("Hãy copy bộ số này vào file constants.py hoặc ml_agent.py")