"""Implement generic search using the game interface in Instructions.md."""


def minimax(game, state, evaluate, depth, max_player=0):
    """Return (value, action) at a fixed depth from max_player's perspective."""
    #b chwck law game over
    #laaw game end return max el begad
    ended, scores = game.is_terminal(state)
    if ended:
        return scores[max_player], None

    #depth is zero but still game lesa b trun 
    if depth == 0:
        return evaluate(game, state, max_player), None
    #dah dor meen delwa2ty max wala min 
    #law heha max start=-inf ans wiseversa
    is_max_turn = game.get_turn(state) == max_player
    best_value = float("-inf") if is_max_turn else float("inf")
    best_action = None

    
    #grab kol moves ,look depth ahead (depth-1) keep mpve best value
    for action in game.get_actions(state):
        child = game.get_successor(state, action) #zy wg3 algo next position
        child_value, _ = minimax(game, child, evaluate, depth - 1, max_player)

        #  > and < btseb the first move ama two moves tie.
        #keep best 
        if is_max_turn and child_value > best_value:
            best_value, best_action = child_value, action
        elif not is_max_turn and child_value < best_value:
            best_value, best_action = child_value, action

    return best_value, best_action

#zay minimax b prone bas branch bad men el awal without trying it 
def alphabeta(game, state, evaluate, depth, max_player=0, *, ordered=False):
    """Return (value, action); use order_moves when ordered and more than one move remains."""
    #alpha=-inf ,bet =+inf 
    return _alphabeta_search(game, state, evaluate, depth, max_player,
                             float("-inf"), float("inf"), ordered)


def _alphabeta_search(game, state, evaluate, depth, max_player, alpha, beta, ordered):
    """Helper that does the real work, carrying alpha and beta down the tree.

    alpha = the best score MAX is already sure to get on the path above.
    beta  = the best (lowest) score MIN is already sure to get on the path above.
    If alpha >= beta, the other player will never let the game reach this
    node, so the remaining moves here cannot matter and we skip them (prune).
    """
    ended, scores = game.is_terminal(state)
    if ended:
        return scores[max_player], None
    if depth == 0:
        return evaluate(game, state, max_player), None

    is_max_turn = game.get_turn(state) == max_player


    #in what order we try moves
    #order=true emta lma byb2a feh aktar mn one ply left
    #khod most promising one
    #last ply depth 1 ordereing 3ady b2a 3lshan ehna mesh b save 7aga
    if ordered and depth > 1:
        actions = order_moves(game, state, evaluate, max_player)
    else:
        actions = game.get_actions(state)

    best_value = float("-inf") if is_max_turn else float("inf")
    best_action = None

    for action in actions:
        child = game.get_successor(state, action)
        child_value, _ = _alphabeta_search(game, child, evaluate, depth - 1,
                                           max_player, alpha, beta, ordered)

        if is_max_turn:
            
            if child_value > best_value:
                best_value, best_action = child_value, action
            alpha = max(alpha, best_value)   #max when go up
        else:
            if child_value < best_value:
                best_value, best_action = child_value, action
            beta = min(beta, best_value)     #min when go down

        if alpha >= beta:
            break

    return best_value, best_action


def order_moves(game, state, evaluate, max_player=0):
    """Return a list or tuple of legal actions by successor score, with stable ties."""
    # Score terminal successors by utility. At a MIN node, lower scores go first.
    is_max_turn = game.get_turn(state) == max_player
    scored = []
    for action in game.get_actions(state):
        child = game.get_successor(state, action)
        ended, scores = game.is_terminal(child)
        if ended:
            score = scores[max_player]
        else:
            score = evaluate(game, child, max_player)
        scored.append((score, action))
    scored.sort(key=lambda pair: pair[0], reverse=is_max_turn)
    return [action for _, action in scored]


def expectimax(game, state, evaluate, depth, max_player=0):
    """Return (value, action) for a MAX decision and uniformly random opposition."""
    # Unit tests call this function on tree fixtures. A chance root has no action.
    ended, scores = game.is_terminal(state)
    if ended:
        return scores[max_player], None
    if depth == 0:
        return evaluate(game, state, max_player), None

    actions = game.get_actions(state)
    if game.get_turn(state) == max_player:
        best_value = float("-inf")
        best_action = None
        for action in actions:
            child = game.get_successor(state, action)
            child_value, _ = expectimax(game, child, evaluate, depth - 1, max_player)
            if child_value > best_value:
                best_value, best_action = child_value, action
        return best_value, best_action

    total = 0
    for action in actions:
        child = game.get_successor(state, action)
        child_value, _ = expectimax(game, child, evaluate, depth - 1, max_player)
        total += child_value
    return total / len(actions), None


def solve_chomp_endgame(game, state, max_player=0):
    """Optional bonus. Return the exact Chomp utility and an optimal move."""
    memo = {}

    def solve(current):
        ended, scores = game.is_terminal(current)
        if ended:
            return scores[max_player], None

        key = (tuple(current.board), game.get_turn(current))
        if key in memo:
            return memo[key]

        is_max_turn = game.get_turn(current) == max_player
        best_value = float("-inf") if is_max_turn else float("inf")
        best_action = None

        for action in game.get_actions(current):
            child_value, _ = solve(game.get_successor(current, action))
            if is_max_turn and child_value > best_value:
                best_value, best_action = child_value, action
            elif not is_max_turn and child_value < best_value:
                best_value, best_action = child_value, action

        memo[key] = (best_value, best_action)
        return memo[key]

    return solve(state)
