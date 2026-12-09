# Utility Board functions - used for the user's move and more importantly computer look ahead

from Constants import *
import random
from os import path, devnull
import sys
import copy


def getScores(board):
    whites = 0
    blacks = 0
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            if board[row][col] == WHITE:
                whites = whites + 1
            elif board[row][col] == BLACK:
                blacks = blacks + 1
    #print('In getScores:   white:', whites, '  black:', blacks)
    return whites, blacks


def getWeightedScore(board, weights):
    # SIGN_PER_COLOR = {         Defined in Constants
    #     WHITE: 1,
    #     EMPTY: 0,
    #     BLACK: -1,
    # }
    score = 0
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            sign = SIGN_PER_COLOR[board[row][col]]
            score = score + (sign * weights[row][col])
    return score


def isOnBoard(row, col):
    # Returns True if the coordinates are located on the 8 by 8 board.
    onBoard = (row >= 0) and (row < BOARD_NROWS) and (col >= 0) and (col < BOARD_NCOLS)
    return onBoard

def isBoardFull(board):
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            if board[row][col] == EMPTY:
                return False
    return True

def isValidMove(board, rowStart, colStart, color):
    if not isOnBoard(rowStart, colStart):
        return False
    if board[rowStart][colStart] != EMPTY:
        return False

    oppColor = OPPOSITE_COLOR[color]

    for rowIncr, colIncr in ALL_DIRECTIONS:
        testRow, testCol = rowStart, colStart
        testRow = testRow + rowIncr  # First step in the row direction
        testCol = testCol + colIncr  # First step in the col direction
        while isOnBoard(testRow, testCol) and board[testRow][testCol] == oppColor:
            # Keep moving in this direction.
            testRow = testRow + rowIncr
            testCol = testCol + colIncr
            if isOnBoard(testRow, testCol) and board[testRow][testCol] == color:
                return True # found a match of the starting color

    return False

def getCountOfPotentialFlips(board, legalMovesList, color):
    # This code builds a new list using the incoming list, and adding an element:
    # the count of # of potential flips for each move
    movesListWithCount = []
    oppColor = OPPOSITE_COLOR[color]

    for move in legalMovesList:
        rowStart, colStart = move  # unpack the tuple
        nTotalPotentialFlips = 0
        for rowIncr, colIncr in ALL_DIRECTIONS:
            testRow = rowStart + rowIncr  # First step in the row direction
            testCol = colStart + colIncr  # First step in the col direction
            nFlipsThisDirection = 0
            outflankFound = False  # assume False until proven True
            if isOnBoard(testRow, testCol) and board[testRow][testCol] == oppColor:
                while True:
                    if not (isOnBoard(testRow, testCol)):
                        break  # ran off an edge, end search in this direction

                    if board[testRow][testCol] == oppColor:  # found opponent token
                        nFlipsThisDirection = nFlipsThisDirection + 1
                        testRow = testRow + rowIncr
                        testCol = testCol + colIncr
                    elif board[testRow][testCol] == color: # found starting color!
                        outflankFound = True
                        break  # count it, and move on to the next direction
                    else:  # must be an empty square
                        break

            if outflankFound:
                nTotalPotentialFlips = nTotalPotentialFlips + nFlipsThisDirection

        thisMoveList = (rowStart, colStart, nTotalPotentialFlips)
        movesListWithCount.append(thisMoveList)

    return movesListWithCount

def getBoardStatus(board, movesList, turn):
    if len(movesList) > 0:   # typical case during play
        return BOARD_STATUS_OK

    # This player has no moves.  Must check if there are moves for the other player:
    oppColor = OPPOSITE_COLOR[turn]
    oppMovesList = getValidMoves(board, oppColor)
    if len(oppMovesList) > 0:  # opponent has moves
        return BOARD_STATUS_SWITCH_TURN

    elif isBoardFull(board):
        return BOARD_STATUS_GAME_OVER

    else:  # Otherwise, still open squares, but neither player can move.
        return BOARD_STATUS_NO_MORE_MOVES

def getValidMoves(board, color):
    # Returns a list of (row, col) tuples of valid moves for the given player on the given board.
    validMoves = []
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            if isValidMove(board, row, col, color):
                validMoves.append((row, col))
    #print('Valid Moves are:', validMoves)
    return validMoves

def hasValidMove(board, color):
    # Return True if a valid move exists for color.
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            if isValidMove(board, row, col, color):
                return True
    return False

def getCountOfAvailableMoves(board):
    nWhites = 0
    nBlacks = 0
    for row in range(BOARD_NROWS):
        for col in range(BOARD_NCOLS):
            if board[row][col] == EMPTY:
                if isValidMove(board, row, col, WHITE):
                    nWhites = nWhites + 1
                if isValidMove(board, row, col, BLACK):
                    nBlacks = nBlacks + 1
    return nWhites, nBlacks


def makeMoveAndFindFlips(board, rowStart, colStart, color):
    board[rowStart][colStart] = color   # Make the move
    #print('setting', color, rowStart, colStart)
    flipList = []
    if color == BLACK:
        oppColor = WHITE
    else:
        oppColor = BLACK

    # Do the flipping of all tokens affected by the move
    for rowIncr, colIncr in ALL_DIRECTIONS:  # for each direction
        nextRow = rowStart
        nextCol = colStart
        rowColsList = []

        foundOneOppColor = False
        while True:  # Look in that direction
            nextRow = nextRow + rowIncr  # Step in the row direction
            nextCol = nextCol + colIncr  # Step in the col direction
            if not isOnBoard(nextRow, nextCol):
                break # nothing in that direction

            nextTokenColor = board[nextRow][nextCol]
            if nextTokenColor == EMPTY:
                break  # nothing in that direction

            elif nextTokenColor == oppColor: # found opposite color
                foundOneOppColor = True
                rowColsList.append((nextRow, nextCol))

            elif nextTokenColor == color: # found starting color
                if not foundOneOppColor:
                    break  # two adjacent tokens of the same starting color

                else:  # found token matching start with at least one opp color in between
                    for rowCol in rowColsList: # turn over all tokens in between
                        if rowCol not in flipList:
                            flipList.append(rowCol)
                    break

    return board, flipList    # game board with move, and list of tokens to animate



# Check the SQUARE_VALUES_GRID for the highest value
# If there are multiple with the highest value, pick one of those at random
def chooseComputerMoveBeginner(movesList):
    bestMoveValue = EVAL_MIN
    matchingBestMovesList = []
    for thisMove in movesList:
        row, col = thisMove  # split into row and col
        thisMoveValue = SQUARE_VALUES_GRID[row][col]
        if thisMoveValue > bestMoveValue:
            bestMoveValue = thisMoveValue
            matchingBestMovesList = [thisMove]
        elif thisMoveValue == bestMoveValue:
            matchingBestMovesList.append(thisMove)

    theMove = random.choice(matchingBestMovesList)
    return theMove

def rowColToGameCoords(row, col):
    # Uses 'official' square naming, columns are letters, rows are numbers
    # A typical move would be:  D4
    colLetters = 'ABCDEFGH'
    rowNumbers = '12345678'
    if (row, col) == (None, None):
        return "--"
    else:
        return f'{colLetters[col]}{rowNumbers[row]}'


# File Utility functions
def fileExists(filePath):
    exists = path.exists(filePath)
    return exists

def writeFile(filePath, textToWrite):
    fileHandle = open(filePath, 'w')
    fileHandle.write(textToWrite)
    fileHandle.close()

def readFile(filePath):
    if not fileExists(filePath):
        print('The file, ' + filePath + ' does not exist - cannot read it.')
        return ''

    fileHandle = open(filePath, 'r')
    data = fileHandle.read()
    fileHandle.close()
    return data

#####################################

# For development debugging
def printBoard(board, message=''):
    print()
    if message != '':
        print(message)
    for row in range(BOARD_NROWS):
        print(board[row])

#### NOT USED (didn't seem to do much to help)
def cornerNeighborCheck(board, row, col, color):
    # Special early check to see if this square is one of 3 neighbors of an empty corner
    # If so, set the value to a large negative number so we do NOT choose it
    # Returns zero if not a corner neighbor.
    # If the corner is empty, then we do NOT want to take any of its neighbors.
    moveTuple = (row, col)
    returnValue = NOT_CORNER_NEIGHBOR  # set default early
    for cornerTuple in CORNERS_TUPLES:
        cornerRow, cornerCol = cornerTuple  # unpack
        if board[cornerRow][cornerCol] == EMPTY:  # if corner is empty, check surrounding squares
            thisCornerSurroundersTuple = CORNERS_SURROUNDINGS_DICT[cornerTuple]
            if moveTuple in thisCornerSurroundersTuple: # the move is in the three surrounding squares
                if moveTuple == CORNERS_DIAGONAL_TUPLES[cornerTuple]: # Diagonal to its open corner
                    if color == WHITE:
                        returnValue =  - VALUE_AVOID_SQUARE
                    else:
                        returnValue =  VALUE_AVOID_SQUARE

                elif moveTuple in CORNERS_HV_NEIGHBORS_DICT[cornerTuple]: # Next to its open corner
                    if color == WHITE:
                        returnValue =  -VALUE_AVOID_SQUARE_HALF
                    else:
                        returnValue =  VALUE_AVOID_SQUARE_HALF
        return returnValue


# Redirect stdout of the Minimax process to a file.  Append to the
# file if it already exists.  Discard the output if Minimax debug
# output is disabled.
def redirectStdout():
    if gEnableMinimaxDebugOutput:
        fileName = 'MinimaxLog.txt'
    else:
        fileName = devnull  # From os
    sys.stdout = open(fileName, 'a', buffering=1)


def chooseEqualMove(equalMovesList):
    if gRandomizeEqualMoves:
        return random.choice(equalMovesList)  # for shipping version
    else:
        return equalMovesList[0]  # for debugging, gives repeatable answers


def startMiniMax(multiProcessingQueue, board, depth, moveNumber):
    redirectStdout()
    print(f'\n-------- {moveNumber=}')
    print(f'startMiniMax start {moveNumber=} {depth=}')
    row, col, valueButDontCare = miniMax(board, depth, WHITE, EVAL_MIN, EVAL_MAX, None, None, moveNumber)
    # for debugging:
    moveString = rowColToGameCoords(row, col)
    print(f'startMiniMax end {moveNumber=} {depth=}: Chose {moveString} ({row} {col}) value={valueButDontCare}')
    multiProcessingQueue.put((row, col))  # save the answer in the mp queue for retrieval by ScenePlay code


# Minimax
def miniMax(board, depth, playerColor, alpha, beta, moveRow, moveCol, moveNumber, indent=''):
    indent += ' '
    print(f'\n{indent}miniMax enter {depth=} player={playerColor} move=({moveRow} {moveCol}) {alpha=} {beta=}')
    if depth == 0:
        value = staticEvaluationFunction(board)
        print(f'{indent}miniMax leave {depth=} player={playerColor} move=({moveRow} {moveCol}) => {value=}\n')
        return None, None, value

    potentialMovesList = getValidMoves(board, playerColor)
    print(f'{indent}Potential moves for {playerColor}:', potentialMovesList)
    if len(potentialMovesList) == 0:
        # Game is not over if the opponent has moves.
        oppColor = OPPOSITE_COLOR[playerColor]
        oppHasMove = hasValidMove(board, oppColor)
        print(f'{indent}{oppHasMove=}')
        if oppHasMove:
            # Player has no moves, but the opponent does.
            dontCareRow, dontCareCol, value = miniMax(board, depth - 1, oppColor, alpha, beta, None, None, moveNumber + 1, indent)
        else:
            # Neither player has a move. Game over.
            value = staticEvaluationFunction(board)
        print(f'{indent}miniMax leave {depth=} player={playerColor} move=({moveRow} {moveCol}) => {value=}\n')
        return None, None, value

    if playerColor == WHITE:  # maximizing (Computer)
        maxEval = EVAL_MIN
        equalMovesList = []

        for potentialMove in potentialMovesList:
            thisRow, thisCol = potentialMove # split up
            newBoard = copy.deepcopy(board)  # Copy board before trying out move
            newBoard, flipList = makeMoveAndFindFlips(newBoard, thisRow, thisCol, WHITE)
            #print(f'\n{indent}Testing computer (WHITE) move (row, col):', thisRow, thisCol)

            for rowColToFlip in flipList:
                row, col = rowColToFlip
                newBoard[row][col] = WHITE
            # This was an attempt to handle the case of corner neighbors, but it didn't work well
            #valueOfThisMove = cornerNeighborCheck(newBoard, row, col, WHITE)
            #if valueOfThisMove == NOT_CORNER_NEIGHBOR:
            dontCareRow, dontCareCol, valueOfThisMove = miniMax(newBoard, depth - 1, BLACK, alpha, beta, thisRow, thisCol, moveNumber + 1, indent)

            # See if this move is better (higher) than best move so far, if so, remember value and row and col
            if valueOfThisMove > maxEval:
                maxEval = valueOfThisMove
                equalMovesList = [potentialMove]
            elif valueOfThisMove == maxEval:
                equalMovesList.append(potentialMove)

            alpha = max(alpha, valueOfThisMove)
            if beta <= alpha:
                print(f'{indent}Prune maximizing: {alpha=} {beta=}')
                break

        maxRow, maxCol = chooseEqualMove(equalMovesList)
        print(f'{indent}miniMax leave {depth=} player={playerColor} move=({moveRow} {moveCol}) => move=({maxRow} {maxCol}) {maxEval=} nEqual={len(equalMovesList)}\n')
        return maxRow, maxCol, maxEval

    else:  # minimizing player (Human, BLACK)
        minEval = EVAL_MAX
        equalMovesList = []

        for potentialMove in potentialMovesList:
            thisRow, thisCol = potentialMove  # split up
            newBoard = copy.deepcopy(board)  # Copy board before trying out move
            newBoard, flipList = makeMoveAndFindFlips(newBoard, thisRow, thisCol, BLACK)
            #print(f'{indent}Testing human (BLACK) response move (row, col):', thisRow, thisCol)

            for rowColToFlip in flipList:
                row, col = rowColToFlip
                newBoard[row][col] = BLACK
            # This was an attempt to handle the case corner neighbors, but it didn't work well
            #valueOfThisMove = cornerNeighborCheck(newBoard, row, col, BLACK)
            #if valueOfThisMove == NOT_CORNER_NEIGHBOR:
            dontCareRow, dontCareCol, valueOfThisMove = miniMax(newBoard, depth - 1, WHITE, alpha, beta, thisRow, thisCol, moveNumber + 1, indent)

            # See if this move is better (lower) than best move so far, if so, remember value and row and col
            if valueOfThisMove < minEval:
                minEval = valueOfThisMove  # set a new minimum evaluation
                equalMovesList = [potentialMove]
            elif valueOfThisMove == minEval:
                equalMovesList.append(potentialMove)

            beta = min(beta, valueOfThisMove)
            if beta <= alpha:
                print(f'{indent}Prune minimizing: {alpha=} {beta=}')
                break

        minRow, minCol = chooseEqualMove(equalMovesList)
        print(f'{indent}miniMax leave {depth=} player={playerColor} move=({moveRow} {moveCol}) => move=({minRow} {minCol}) {minEval=} nEqual={len(equalMovesList)}\n')
        return minRow, minCol, minEval


# Evaluate the board using the number of squares occupied by each
# player, mobility, and board position, unless the game is over.
# Evaluate the board from the perspective of the maximizing player,
# White.
#
# Return a value in the interval [-1.0, 1.0], where -1.0 indicates
# Black wins, 0.0 indicates a tie, and 1.0 indicates White wins.
#
# Scores for the number of squares, mobility, and board position
# are normalized to be in the interval [-1.0, 1.0].
#
# Compute moveNumber from the total number of discs on the board.
def staticEvaluationFunction(board):
    nWhiteDiscs, nBlackDiscs = getScores(board)
    nTotalDiscs = nWhiteDiscs + nBlackDiscs
    moveNumber = nTotalDiscs

    nWhiteAvailableMoves, nBlackAvailableMoves = getCountOfAvailableMoves(board)
    nTotalAvailableMoves = nWhiteAvailableMoves + nBlackAvailableMoves

    if nTotalAvailableMoves == 0:
        # Game over.
        if nWhiteDiscs > nBlackDiscs:
            value = 1.0  # White wins
        elif nBlackDiscs > nWhiteDiscs:
            value = -1.0  # Black wins
        else:
            value = 0.0  # It's a tie

        print(f'SEF (game over): {moveNumber=} {value=}')
        return value

    # Find the difference in number of discs.
    # Normalize the difference to be in the interval [-1.0, 1.0].
    difference = (nWhiteDiscs - nBlackDiscs) / nTotalDiscs
    assert -1.0 <= difference <= 1.0, f'{difference=}'  # DEBUGGING

    # Find the mobility, i.e., the difference in the number of possible moves.
    # Normalize the mobility to be in the interval [-1.0, 1.0].
    mobility = (nWhiteAvailableMoves - nBlackAvailableMoves) / nTotalAvailableMoves
    assert -1.0 <= mobility <= 1.0, f'{mobility=}'  # DEBUGGING

    # Evaluate the board position using a weighted value for each occupied square.
    # Normalize the position to be in the interval [-1.0, 1.0].
    position = getWeightedScore(board, SQUARE_VALUES_GRID) / TOTAL_WEIGHT
    assert -1.0 <= position <= 1.0, f'{position=}'  # DEBUGGING

    # Combine difference, mobility and position using different
    # weights for each phase of the game.  The sum of the weights
    # for each phase must add up 1 in order for the result to be
    # normalized in the interval [-1.0, 1.0].
    phase_weights = (
        (0.15, 0.60, 0.25),  # early game
        (0.20, 0.20, 0.60),  # mid-game
        (0.80, 0.00, 0.20),  # end game
    )
    # DEBUGGING
    for weights in phase_weights:
        assert math.isclose(sum(weights), 1.0), f'{weights=}'

    if moveNumber < 16:  # early game
        phase = 0
    elif moveNumber < 56:  # mid-game
        phase = 1
    else:  # end game
        phase = 2

    weightDiff, weightMobility, weightPosition = phase_weights[phase]

    scaledDiff = weightDiff * difference
    scaledMobility = weightMobility * mobility
    scaledPosition = weightPosition * position

    value = scaledDiff + scaledMobility + scaledPosition
    assert -1.0 <= value <= 1.0, f'{value=}'  # DEBUGGING

    print(f'SEF values: {moveNumber=} {scaledDiff=:.3f} {scaledMobility=:.3f} {scaledPosition=:.3f} {value=:.3f}')
    return value