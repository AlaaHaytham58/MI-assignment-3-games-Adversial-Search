"""Score nonterminal positions from a fixed MAX perspective."""

#mohem PLAYABLE_THREAT>UNSUPPORTED_THREAT>OPEN_TWO
PLAYABLE_THREAT = 50     # n2s one w connect 4 row
UNSUPPORTED_THREAT = 10  # n2s one w connect 4 row bas lesa cell el t7t fadya
OPEN_TWO = 2             # 2 circles only still 

#3rft to2f f makan s7 wala la2 
def _gap_is_playable(board, row, col):
    
    #5 bottom cell in row ,o is top 
    #or the cell directly below it (row + 1) is already filled stop on it.
    return row == len(board) - 1 or board[row + 1][col] is not None


def evaluate_connect_four(game, state, max_player):
    """Use Connect Four features to return a finite score between -1000 and 1000."""
    #each line is tuple (row,column)
    board = state.board #6*7
    opponent = 1 - max_player
    score = 0

    # Step 1: Loop every linein 4 (horizontal, vertical, 2diagonal).
    for line in game.lines:
        cells = [board[row][col] for row, col in line]
        mine = cells.count(max_player)
        theirs = cells.count(opponent)
        empty = cells.count(None)

        # A line 3ndo BOTH palyers can never become four in a row
        if mine and theirs:
            continue

        # reaching here means the 4 cells are only filled by one player 
        #+1 if it's MAX's line, −1 if the opponent's
        sign = 1 if mine else -1
        discs = mine or theirs

        #3 disc and 1 gap-.therat
        if discs == 3 and empty == 1:
            gap_row, gap_col = line[cells.index(None)]
            if _gap_is_playable(board, gap_row, gap_col):
                score += sign * PLAYABLE_THREAT
            else:
                score += sign * UNSUPPORTED_THREAT

        # Two discs and two gaps
        elif discs == 2 and empty == 2:
            score += sign * OPEN_TWO

    return max(-999, min(999, score))


def _has_winning_bite(game, state):
    mover = game.get_turn(state)
    for action in game.get_actions(state):
        ended, scores = game.is_terminal(game.get_successor(state, action))
        if ended and scores[mover] > scores[1 - mover]:
            return True
    return False


def evaluate_chomp(game, state, max_player):
    """Use the bar shape and side to move to score Chomp."""
    mover = game.get_turn(state)
    sign = 1 if mover == max_player else -1

    if _has_winning_bite(game, state):
        return sign * 900

    safe = 0
    for action in game.get_actions(state):
        child = game.get_successor(state, action)
        ended, _ = game.is_terminal(child)
        if ended:
            continue
        if not _has_winning_bite(game, child):
            safe += 1

    if safe == 0:
        return sign * -800
    return sign * min(500, 10 * safe)

