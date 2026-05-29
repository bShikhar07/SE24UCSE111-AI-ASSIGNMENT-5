import math
import random


class NimGame:
    def __init__(self, stones=10, current_player=1):
        self.stones = stones
        self.current_player = current_player

    def clone(self):
        return NimGame(self.stones, self.current_player)

    def available_moves(self):
        return [move for move in [1, 2, 3] if move <= self.stones]

    def make_move(self, move):
        self.stones -= move
        self.current_player *= -1

    def undo_move(self, move):
        self.stones += move
        self.current_player *= -1

    def winner(self):
        if self.stones == 0:
            return -self.current_player
        return None

    def is_terminal(self):
        return self.stones == 0


# ============================================================
# 1. MINIMAX SEARCH
# ============================================================

def minimax(game, maximizing):
    winner = game.winner()

    if winner == 1:
        return 1
    elif winner == -1:
        return -1

    if maximizing:
        best_score = -math.inf

        for move in game.available_moves():
            game.make_move(move)

            score = minimax(game, False)

            game.undo_move(move)

            best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for move in game.available_moves():
            game.make_move(move)

            score = minimax(game, True)

            game.undo_move(move)

            best_score = min(best_score, score)

        return best_score


def best_move_minimax(game):
    best_score = -math.inf
    best_move = None

    for move in game.available_moves():
        game.make_move(move)

        score = minimax(game, False)

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# ============================================================
# 2. ALPHA-BETA PRUNING
# ============================================================

def alpha_beta(game, alpha, beta, maximizing):
    winner = game.winner()

    if winner == 1:
        return 1
    elif winner == -1:
        return -1

    if maximizing:
        value = -math.inf

        for move in game.available_moves():
            game.make_move(move)

            value = max(
                value,
                alpha_beta(game, alpha, beta, False)
            )

            game.undo_move(move)

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = math.inf

        for move in game.available_moves():
            game.make_move(move)

            value = min(
                value,
                alpha_beta(game, alpha, beta, True)
            )

            game.undo_move(move)

            beta = min(beta, value)

            if beta <= alpha:
                break

        return value


def best_move_alpha_beta(game):
    best_score = -math.inf
    best_move = None

    for move in game.available_moves():
        game.make_move(move)

        score = alpha_beta(
            game,
            -math.inf,
            math.inf,
            False
        )

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# ============================================================
# 3. HEURISTIC ALPHA-BETA SEARCH
# ============================================================

def heuristic_evaluation(game):
    """
    Heuristic:
    Positions where stones are multiple of 4
    are considered weak positions.
    """

    if game.stones % 4 == 0:
        return -10

    return 10


def heuristic_alpha_beta(game, depth, alpha, beta, maximizing):
    winner = game.winner()

    if winner == 1:
        return 100

    elif winner == -1:
        return -100

    if depth == 0:
        return heuristic_evaluation(game)

    if maximizing:
        value = -math.inf

        for move in game.available_moves():
            game.make_move(move)

            value = max(
                value,
                heuristic_alpha_beta(
                    game,
                    depth - 1,
                    alpha,
                    beta,
                    False
                )
            )

            game.undo_move(move)

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = math.inf

        for move in game.available_moves():
            game.make_move(move)

            value = min(
                value,
                heuristic_alpha_beta(
                    game,
                    depth - 1,
                    alpha,
                    beta,
                    True
                )
            )

            game.undo_move(move)

            beta = min(beta, value)

            if beta <= alpha:
                break

        return value


def best_move_heuristic(game, depth=4):
    best_score = -math.inf
    best_move = None

    for move in game.available_moves():
        game.make_move(move)

        score = heuristic_alpha_beta(
            game,
            depth,
            -math.inf,
            math.inf,
            False
        )

        game.undo_move(move)

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


# ============================================================
# 4. MONTE-CARLO TREE SEARCH (MCTS)
# ============================================================

class MCTSNode:
    def __init__(self, game, parent=None, move=None):
        self.game = game.clone()
        self.parent = parent
        self.move = move

        self.children = []
        self.visits = 0
        self.wins = 0

        self.untried_moves = game.available_moves()

    def uct_score(self, exploration=1.41):
        if self.visits == 0:
            return math.inf

        return (
            self.wins / self.visits +
            exploration * math.sqrt(
                math.log(self.parent.visits) / self.visits
            )
        )

    def select_child(self):
        return max(
            self.children,
            key=lambda child: child.uct_score()
        )

    def expand(self):
        move = random.choice(self.untried_moves)

        self.untried_moves.remove(move)

        next_game = self.game.clone()

        next_game.make_move(move)

        child = MCTSNode(next_game, self, move)

        self.children.append(child)

        return child

    def update(self, result):
        self.visits += 1
        self.wins += result


def random_playout(game):
    sim_game = game.clone()

    while not sim_game.is_terminal():
        move = random.choice(sim_game.available_moves())

        sim_game.make_move(move)

    return sim_game.winner()


def monte_carlo_tree_search(game, iterations=1000):
    root = MCTSNode(game)

    for _ in range(iterations):

        node = root

        # Selection
        while not node.untried_moves and node.children:
            node = node.select_child()

        # Expansion
        if node.untried_moves:
            node = node.expand()

        # Simulation
        result = random_playout(node.game)

        # Backpropagation
        while node is not None:
            node.update(result)

            node = node.parent

    best_child = max(
        root.children,
        key=lambda child: child.visits
    )

    return best_child.move


# ============================================================
# TEST CASES
# ============================================================

def test_minimax():
    print("===== TESTING MINIMAX =====")

    game = NimGame(stones=7)

    move = best_move_minimax(game)

    print("Best move:", move)

    assert move in [1, 2, 3]


def test_alpha_beta():
    print("===== TESTING ALPHA-BETA =====")

    game = NimGame(stones=10)

    move = best_move_alpha_beta(game)

    print("Best move:", move)

    assert move in [1, 2, 3]


def test_heuristic_alpha_beta():
    print("===== TESTING HEURISTIC SEARCH =====")

    game = NimGame(stones=15)

    move = best_move_heuristic(game, depth=4)

    print("Heuristic move:", move)

    assert move in [1, 2, 3]


def test_mcts():
    print("===== TESTING MCTS =====")

    game = NimGame(stones=12)

    move = monte_carlo_tree_search(game, iterations=500)

    print("MCTS move:", move)

    assert move in [1, 2, 3]


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    test_minimax()
    print()

    test_alpha_beta()
    print()

    test_heuristic_alpha_beta()
    print()

    test_mcts()
    print()

    print("All test cases executed successfully.")
