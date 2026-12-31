# SCENE_PLAY
#
# This is where the game play happens
#
# This is implemented using a Model-View-Controller approach
#
# - The Controller is a Scene (as defined by pyghelpers).
#    It creates a Model and a View and communicates with both
# - The Model contains and manipulates all the data for the game
# - The View draws everything in the window

import random
import sys
from Constants import *
from BoardFunctions import *
from Dialogs import *
import pygame
import pygwidgets
import pyghelpers
import multiprocessing # Needed to show spinning arrow while "thinking"


SQUARE_SIZE  = 80  # size of the tokens and individual board spaces in pixels
HALF_SQUARE_SIZE = int(SQUARE_SIZE / 2) # half size of the tokens and individual board spaces in pixels
X_MARGIN = int((WINDOW_WIDTH - (BOARD_NCOLS * SQUARE_SIZE)) / 2)
Y_MARGIN = int((WINDOW_HEIGHT - (BOARD_NROWS * SQUARE_SIZE)) / 2)
HEIGHT_OF_DISC_IN_TRAY = 16

COLOR_GREEN = (0, 255, 0)
COLOR_WHITE = (200, 200, 200)
COLOR_BLACK = (0, 0, 0)
TURN = 'turn'
NOT_TURN = 'not turn'



class View():
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.window = pygame.display.set_mode((self.width, self.height))
        self.basicFont = pygame.font.SysFont(None, 36)
        self.messageTextField = pygwidgets.DisplayText(self.window, (0, 18), '',  fontSize=42,
                                                     width=WINDOW_WIDTH,  justified='center', textColor=WHITE_TEXT)

        self.scoresBlack = pygwidgets.ImageCollection(self.window, (10, 10),
                                                      {TURN: 'images/scoreTurn.png',
                                                       NOT_TURN: 'images/scoreNotTurn.png'}, TURN)
        self.scoresWhite = pygwidgets.ImageCollection(self.window, (858, 10),
                                                      {TURN: 'images/scoreTurn.png',
                                                       NOT_TURN: 'images/scoreNotTurn.png'}, NOT_TURN)
        self.blackScoreTitle = pygwidgets.DisplayText(self.window, (35, 15), 'BLACK', fontSize=36,
                                                      justified='right', textColor=BLACK_TEXT)
        self.blackScore = pygwidgets.DisplayText(self.window, (28, 35), '2', fontSize=38,
                                                    justified='center', textColor=BLACK_TEXT, width=100,
                                                    fontName='fonts/Idigital-Medium.otf')
        self.whiteScoreTitle = pygwidgets.DisplayText(self.window, (878, 15), 'WHITE',  fontSize=36,
                                                     justified='left', textColor=WHITE_TEXT)
        self.whiteScore = pygwidgets.DisplayText(self.window, (866, 35), '2',  fontSize=38,
                                                     justified='center', textColor=WHITE_TEXT, width=100,
                                                     fontName='fonts/Idigital-Medium.otf')


        whiteTuples = (('whiteToBlack_right_1.png', .045), ('whiteToBlack_right_2.png', .045), ('whiteToBlack_right_3.png', .045),
                               ('whiteToBlack_right_4.png', .045), ('whiteToBlack_right_5.png', .045), ('whiteToBlack_right_6.png', .045),
                               ('whiteToBlack_right_7.png', .045), ('whiteToBlack_right_8.png', .045), ('whiteToBlack_right_9.png', .045))
        blackTuples = (('blackToWhite_left_1.png', .045), ('blackToWhite_left_1.png', .045), ('blackToWhite_left_1.png', .045),
                              ('blackToWhite_left_4.png', .045), ('blackToWhite_left_5.png', .045), ('blackToWhite_left_6.png', .045),
                              ('blackToWhite_left_7.png', .045), ('blackToWhite_left_8.png', .045), ('blackToWhite_left_9.png', .045))
        emptyTuples = (('empty.png', .2), ('empty.png', .2)) # Animations must have at least two frames

        # Build the visual representation of the board
        self.fullBoardImage = pygwidgets.Image(self.window, (X_MARGIN, Y_MARGIN), 'images/board.jpeg')
        self.rowLabels = pygwidgets.Image(self.window, (X_MARGIN - 19, Y_MARGIN), 'images/rowLabels.jpg')
        self.columnLabels = pygwidgets.Image(self.window, (X_MARGIN, Y_MARGIN - 20), 'images/colLabels.jpg')
        self.tokenImages  = []
        for row in range(BOARD_NROWS):
            rowOfTokens = []
            for col in range(BOARD_NCOLS):
                loc = X_MARGIN + (col * SQUARE_SIZE), Y_MARGIN + (row * SQUARE_SIZE)
                oToken = pygwidgets.AnimationCollection(self.window, loc,
                                                        {WHITE:whiteTuples, BLACK:blackTuples, EMPTY:emptyTuples}, BLACK,
                                                        path='images/tokens/', autoStart=False, showFirstImageAtEnd=False)
                rowOfTokens.append(oToken)
            self.tokenImages.append(rowOfTokens)

        self.potentialMovesList = []
        self.oCircularArrow = pygwidgets.Image(self.window, (0, 0),
                                          'images/circleArrow.png')
        width, height = self.oCircularArrow.getSize()
        center = ((WINDOW_WIDTH // 2) - (width // 2),
                       (WINDOW_HEIGHT // 2) - (height // 2))
        self.oCircularArrow.setLoc(center)
        self.circularArrowShow(False)

        self.trayLeft = pygwidgets.Image(self.window, (40, 150), 'images/tray.png')
        self.trayRight = pygwidgets.Image(self.window, (880, 150), 'images/tray.png')
        self.blackDiscH = pygwidgets.Image(self.window, (0, 0), 'images/tokens/discBlackH.png')
        self.whiteDiscH = pygwidgets.Image(self.window, (0, 0), 'images/tokens/discWhiteH.png')
        self.TRAY_BOTTOM_BLACK_X = 48
        self.TRAY_BOTTOM_WHITE_X = 888
        self.TRAY_BOTTOM_Y = 640
        self.soundFlip = pygwidgets.SoundEffect('sounds/flip.wav')
        self.startGame()

    def startGame(self):
        self.highlightingMove = False
        self.selectedMoveRect = None

        self.nWhiteTokensLeft = 30
        self.nBlackTokensLeft = 30
        self.activeTray = BLACK
        self.showScores(2, 2)


    def setBoardData(self, board):
        for row in range(BOARD_NROWS):
            for col in range(BOARD_NCOLS):
                color = board[row][col]
                oToken = self.tokenImages[row][col]
                oToken.replace(color, reset=True)  # show color, stop at frame 1


    def setTurn(self, turn):
        self.turn = turn
        if self.turn == WHITE:
            self.setMessageText("White's turn")
            self.scoresWhite.replace(TURN)
            self.scoresBlack.replace(NOT_TURN)
        elif self.turn == BLACK:
            self.setMessageText("Black's turn")
            self.scoresWhite.replace(NOT_TURN)
            self.scoresBlack.replace(TURN)
        elif turn is None:  # end game
            self.scoresWhite.replace(NOT_TURN)
            self.scoresBlack.replace(NOT_TURN)

    def setMessageText(self, text):
        self.messageTextField.setText(text)

    def setLegalMoves(self, potentialMovesList):
        # Each element is a tuple of (row, col, count)
        self.potentialMovesList = potentialMovesList.copy()

    def clearLegalMoves(self):
        self.potentialMovesList = []

    def circularArrowShow(self, show):
        if show:
            self.oCircularArrow.show()
        else:
            self.oCircularArrow.hide()

    def circularArrowRotate(self, degrees):
        if degrees == 0:   # Special case
            self.oCircularArrow.rotateTo(0)
        else:
            self.oCircularArrow.rotate(10)

    def showScores(self, blackScore, whiteScore):
        self.blackScore.setText(blackScore)
        self.whiteScore.setText(whiteScore)

    def draw(self):
        # Draw the board and all the tokens
        self.fullBoardImage.draw()
        if self.highlightingMove:
            pygame.draw.rect(self.window, COLOR_GREEN, self.selectedMoveRect, 4)
        for row in range(BOARD_NROWS):
            for col in range(BOARD_NCOLS):
                oToken = self.tokenImages[row][col]
                oToken.draw()


        if self.turn == WHITE:
            playerColor = COLOR_WHITE
        else:
            playerColor = COLOR_BLACK
        potentialMove = None   # To fix silly warning message (should not be needed)

        # Show an empty circle with the count of potential flips inside
        for potentialMove in self.potentialMovesList:
            # Each potential move is a tuple of (row, col, count)
            row, col, count = potentialMove
            center = ((X_MARGIN + (col * SQUARE_SIZE) + HALF_SQUARE_SIZE) - 1,
                           (Y_MARGIN + (row * SQUARE_SIZE) + HALF_SQUARE_SIZE) - 1)
            pygame.draw.circle(self.window, playerColor, center, 32, width=2)

            countText = "+" + str(count)
            if count < 10:
                xLoc = center[0] - 17  # positioning for 1-digit numbers
            else:
                xLoc = center[0] - 25  # positioning for 2-digit numbers
            countLoc = (xLoc, center[1] - 13)

            self.textSurface = self.basicFont.render(countText, True, playerColor)
            self.window.blit(self.textSurface, countLoc)

        self.messageTextField.draw()

        self.columnLabels.draw()
        self.rowLabels.draw()
        self.scoresBlack.draw()
        self.scoresWhite.draw()
        self.whiteScoreTitle.draw()
        self.whiteScore.draw()
        self.blackScoreTitle.draw()
        self.blackScore.draw()
        self.oCircularArrow.draw()
        self.trayLeft.draw()
        self.trayRight.draw()
        yOffset = 0
        for i in range(self.nBlackTokensLeft):
            self.blackDiscH.setLoc((self.TRAY_BOTTOM_BLACK_X, self.TRAY_BOTTOM_Y- yOffset))
            self.blackDiscH.draw()
            yOffset = yOffset + HEIGHT_OF_DISC_IN_TRAY
        yOffset = 0
        for i in range(self.nWhiteTokensLeft):
            self.whiteDiscH.setLoc((self.TRAY_BOTTOM_WHITE_X, self.TRAY_BOTTOM_Y - yOffset))
            self.whiteDiscH.draw()
            yOffset = yOffset + HEIGHT_OF_DISC_IN_TRAY

    def decrementTokenCount(self):
        if self.activeTray == BLACK:
            self.nBlackTokensLeft = self.nBlackTokensLeft - 1
            self.activeTray = WHITE
        else:
            self.nWhiteTokensLeft = self.nWhiteTokensLeft - 1
            self.activeTray = BLACK

    def startFlipAnimation(self, row, col):
        self.oAnimatingToken = self.tokenImages[row][col]
        self.oAnimatingToken.start()
        self.soundFlip.play()

    def updateFlipAnimation(self):
        doneAnimatingOneToken = self.oAnimatingToken.update()  #returns True at end
        return doneAnimatingOneToken

    def highlightMove(self, theRow, theCol):
        # Add a highlight to show the last move made
        self.highlightingMove = True
        self.selectedMoveRect = pygame.Rect((X_MARGIN + (theCol * SQUARE_SIZE) + 1),
                                            (Y_MARGIN + (theRow * SQUARE_SIZE) + 1),
                                            SQUARE_SIZE - 4, SQUARE_SIZE - 4)



class Model():
    def __init__(self):
        self.gameBoard = []

    def startGame(self):
        # Set up a 'gameBoard' nested list with every cell initially set to EMPTY.
        self.gameBoard = []
        for row in range(BOARD_NROWS):
            self.gameBoard.append([EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY, EMPTY])

        # Now add in the starting tiles in the proper places
        #  Initial setup for a game
        self.setPieceInGameBoard(3, 4, BLACK)   # E4
        self.setPieceInGameBoard(3, 3, WHITE)   # D4
        self.setPieceInGameBoard(4, 4, WHITE)   # E5
        self.setPieceInGameBoard(4, 3, BLACK)  #  D5
        return self.gameBoard

    def setPieceInGameBoard(self, row, col, color):
        self.gameBoard[row][col] = color

    def getPieceInGameBoard(self, row, col):
        return self.gameBoard[row][col]

    def setTurn(self, whoseTurn):
        self.turn = whoseTurn

    def getGameBoard(self):
        return self.gameBoard

    def getGameScores(self):
        nWhites, nBlacks = getScores(self.gameBoard)
        return nWhites, nBlacks


    #### FOR AUTOMATED COMPUTER MOVES ###############
    def setLevel(self, computerSmartness):
        self.computerSmartness = computerSmartness

    def makeMove(self, rowStart, colStart):
        self.gameBoard, flipList = makeMoveAndFindFlips(self.gameBoard, rowStart, colStart, self.turn)
        return self.gameBoard, flipList




# States:
STATE_START_MOVE = 'start move'
STATE_CHOOSING_HUMAN_MOVE = 'waiting'
STATE_COMPUTER_TURN = 'computer_turn'
STATE_CHOOSING_COMPUTER_MOVE = 'choose computer move'
STATE_THINKING_REAL = 'thinking_real'
STATE_THINKING_FAKE = 'thinking_fake'
STATE_TAKE_MOVE = 'take move'
STATE_ANIMATE_FLIP = 'animate flip'
STATE_GAME_OVER = 'game over'



class ScenePlay(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window
        self.homeButton = pygwidgets.CustomButton(self.window, (5, 720),
                                                up='images/buttons/homeUp.png',
                                                over='images/buttons/homeOver.png',
                                                down='images/buttons/homeDown.png',
                                                disabled='images/buttons/homeDisabled.png')

        self.restartButton = pygwidgets.CustomButton(self.window, (415, 720),
                                                up='images/buttons/restartUp.png',
                                                over='images/buttons/restartOver.png',
                                                down='images/buttons/restartDown.png',
                                                disabled='images/buttons/restartDisabled.png')

        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png',
                                                  disabled='images/buttons/quitDisabled.png')
        
        self.whiteScoreRect = pygame.Rect(866, 10, 128, 74)

        self.soundBuzz = pygwidgets.SoundEffect('sounds/buzz.wav')
        soundApplause1 = pygwidgets.SoundEffect('sounds/applause1.wav')
        soundApplause2 = pygwidgets.SoundEffect('sounds/applause2.wav')
        soundApplause3 = pygwidgets.SoundEffect('sounds/applause3.wav')
        self.soundApplauseList = [soundApplause1, soundApplause2, soundApplause3]
        self.soundComputerWins = pygwidgets.SoundEffect('sounds/computerWins.wav')
        self.soundTieGame = pygwidgets.SoundEffect('sounds/tieGame.wav')
        self.soundHumanBlip = pygwidgets.SoundEffect('sounds/humanBlip.wav')
        self.soundComputerBlip = pygwidgets.SoundEffect('sounds/computerBlip.wav')

        self.oView = View(WINDOW_WIDTH, WINDOW_HEIGHT)  # create the view
        self.oModel = Model()  # create the model
        self.multiProcessQueue = multiprocessing.Manager().Queue()
        self.gameMovesList = []  # list of moves taken in the game (for logging)

        self.state = STATE_START_MOVE


    def enter(self, dataDict):  # Arrived from start screen or high scores screen
        # dataDict is a dictionary containing a level (chosen from start screen)
        if dataDict is not None: # coming from Home scene
            self.gameMode = dataDict['mode']  # HUMAN_VS_COMPUTER or HUMAN_VS_HUMAN
            self.level = dataDict['level']  # BEGINNER, AMATEUR, AVERAGE, EXPERT, HUMAN vs HUMAN

        if self.gameMode == HUMAN_VS_COMPUTER:
            self.computerSmartness = self.level
            self.levelText = pygwidgets.DisplayText(self.window, (855, 97),
                                                            'Level: ' + self.computerSmartness,
                                                            textColor=WHITE_TEXT,
                                                            justified='center', fontSize=24, width=134)
            self.oModel.setLevel(self.computerSmartness)

        else: # HUMAN_VS_HUMAN
            self.levelText = pygwidgets.DisplayText(self.window, (855, 97),
                                                            'Human v Human',
                                                            textColor=WHITE_TEXT,
                                                            justified='center', fontSize=24, width=134)

        self.startGame()    # sets self.turn

    def startGame(self):
        # Black always goes first
        self.switchTurn(startGame=True)  # Force game to start with BLACK
        startingData = self.oModel.startGame()
        self.oView.setBoardData(startingData)
        self.oView.startGame()
        self.gameMovesList = []
        self.gameBoard = self.oModel.getGameBoard()
        self.validMoves = getValidMoves(self.gameBoard, BLACK)  # no need to check for zero moves
        self.state = STATE_START_MOVE
        self.nMoveNumber = 4  # Essentially, 4 moves have been made at the start of each game
        self.restartButton.disable()  # first move


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:
            if self.quitButton.handleEvent(event):
                pygame.quit()
                sys.exit()

            elif self.homeButton.handleEvent(event):
                self.homeButton.setIdle()
                self.goToScene(SCENE_HOME)

            elif self.restartButton.handleEvent(event):
                self.startGame()   # sets self.turn

            elif event.type == pygame.MOUSEBUTTONUP:
                if (event.button == 4) or (event.button == 5):  # Scroll wheel up or down - ignore
                    # I'm surprised, but pygame generates a MOUSEBUTTONUP for this
                    break  # ignore

                elif self.state == STATE_CHOOSING_HUMAN_MOVE:
                    x, y = event.pos

                    # FOR TESTING ONLY - hold down SHIFT and click on the white score to force a game over
                    keysList = pygame.key.get_pressed()
                    shiftDown = keysList[pygame.K_LSHIFT] or keysList[pygame.K_RSHIFT]
                    if shiftDown and self.whiteScoreRect.collidepoint(x, y):
                        bScore = 0
                        wScore = 0
                        for x in range(BOARD_NROWS):
                            for y in range(BOARD_NCOLS):
                                current =  self.oModel.getPieceInGameBoard(x, y)
                                if current == EMPTY:
                                    if random.randrange(0, 2) == 1:
                                        self.oModel.setPieceInGameBoard(x, y, BLACK)
                                        current = BLACK
                                    else:
                                        self.oModel.setPieceInGameBoard(x, y, WHITE)
                                        current = WHITE
                                self.gameMovesList.append((current, x, y))
                                if current == BLACK:
                                    bScore = bScore + 1
                                else:
                                    wScore = wScore + 1

                        self.oView.showScores(bScore, wScore)
                        self.oView.draw()
                        self.draw()
                        pygame.display.update()  # force update
                        self.handleGameOver(bScore, wScore)
                        self.startGame()
                        return
                    # FOR TESTING ONLY

                    if x < X_MARGIN or x > X_MARGIN + (BOARD_NCOLS * SQUARE_SIZE):
                        #self.soundBuzz.play()    Not on board - just ignore
                        return  # out of bounds left or right

                    if y < Y_MARGIN or y > Y_MARGIN + (BOARD_NROWS * SQUARE_SIZE):
                        #self.soundBuzz.play()    Not on board - just ignore
                        return # out of bounds top or bottom

                    col = (x - X_MARGIN) // SQUARE_SIZE
                    row = (y - Y_MARGIN) // SQUARE_SIZE
                    #print('Move is:', row, col)

                    if (row, col) not in self.legalMovesList:
                        self.soundBuzz.play()  # not a valid move
                        return

                    self.gameBoard, self.flipList = self.oModel.makeMove(row, col)
                    self.gameMovesList.append((self.turn, row, col))
                    whiteScore, blackScore = self.oModel.getGameScores()
                    self.oView.showScores(blackScore, whiteScore)
                    self.oView.decrementTokenCount()

                    #for row in self.gameBoard:
                        #print(row)
                    #print('FlipList', self.flipList)
                    self.soundHumanBlip.play()
                    self.oView.setBoardData(self.gameBoard)
                    self.oView.highlightMove(row, col)
                    self.oView.clearLegalMoves()
                    self.oView.startFlipAnimation(row, col)
                    self.doneFlippingOneToken = True  # starting condition for animation
                    self.state = STATE_ANIMATE_FLIP


    def switchTurn(self, startGame=False):
        # Call this method to switch from Black to White or White to Black
        # It has an optional parameter which is only used to start the game

        if startGame or (self.turn == BLACK):
            self.turn = WHITE
            self.oModel.setTurn(WHITE)
            self.oView.setTurn(WHITE)
            self.oView.setMessageText("White's turn")

        else:  # switch to BLACK
            self.turn = BLACK
            self.oModel.setTurn(BLACK)
            self.oView.setTurn(BLACK)
            self.oView.setMessageText("Black's turn")


    def update(self):  # Called in every frame
        #print(self.state)
        self.gameBoard = self.oModel.getGameBoard()

        # GAME LOGIC HERE - based on state
        if self.state == STATE_START_MOVE:
            self.switchTurn()
            self.nMoveNumber = self.nMoveNumber + 1
            self.legalMovesList = getValidMoves(self.gameBoard, self.turn)
            boardStatus = getBoardStatus(self.gameBoard, self.legalMovesList, self.turn)

            if boardStatus == BOARD_STATUS_OK:
                movesWithCountList = getCountOfPotentialFlips(self.gameBoard, self.legalMovesList, self.turn)
                self.oView.setLegalMoves(movesWithCountList)
                if self.turn == BLACK:
                    self.state = STATE_CHOOSING_HUMAN_MOVE
                else:  # WHITE
                    if self.gameMode == HUMAN_VS_COMPUTER:
                        self.state = STATE_COMPUTER_TURN
                    else:  # HUMAN_VS_HUMAN
                        self.state = STATE_CHOOSING_HUMAN_MOVE

            elif boardStatus == BOARD_STATUS_SWITCH_TURN:
                if self.turn == WHITE:
                    theText = f"White has no moves available.  Switching to Black's turn."
                else:
                    theText = f"Black has no moves available.  Switching to White's turn."

                dontCare = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo=None, locX=200, locY=200)
                self.state = STATE_START_MOVE  # This will switch turns to the other player

            elif boardStatus in (BOARD_STATUS_GAME_OVER, BOARD_STATUS_NO_MORE_MOVES):
                if boardStatus == BOARD_STATUS_NO_MORE_MOVES:
                    theText = f"Neither player can move, game is over."
                    dontCare = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo=None, locX=200, locY=200)

                whiteScore, blackScore = self.oModel.getGameScores()
                self.handleGameOver(blackScore, whiteScore)

            else:
                print('Unhandled board status', boardStatus)   # for debugging


        elif self.state == STATE_COMPUTER_TURN:
            self.homeButton.disable()
            self.restartButton.disable()
            self.quitButton.disable()
            onlyOneMove = (len(self.legalMovesList) == 1)
            if (self.computerSmartness == COMPUTER_LEVEL_BEGINNER) or onlyOneMove:
                # For simple move, pretend to be thinking for a given amount of time
                if onlyOneMove:  # only one move, wait a second
                    timeToWait = 1.0
                else:  # pick some random amount of time to simulate thinking
                    timeToWait = random.randrange(1000, 2200) / 1000.
                self.oTimer = pyghelpers.Timer(timeToWait)
                self.oTimer.start()
                self.oView.circularArrowRotate(0)
                self.oView.circularArrowShow(True)
                self.state = STATE_THINKING_FAKE  #  Make the circular arrow spin

            else:  # start real AI stuff
                # Use different depths for the different levels
                depth = DEPTH_DICT[self.computerSmartness]

                # Create and start process to do real "artificial intelligence" minimax algorithm for white (computer, maximizing)
                self.generateMoveProcess = multiprocessing.Process(target=startMiniMax,
                                                args=(self.multiProcessQueue, self.gameBoard, depth, self.nMoveNumber )) # player, opponent
                self.generateMoveProcess.start()
                self.oView.circularArrowRotate(0)
                self.oView.circularArrowShow(True)

                # Go into waiting mode until above finds the move to take
                self.state = STATE_THINKING_REAL

        elif self.state == STATE_THINKING_FAKE:
            self.oView.circularArrowRotate(10)  # spin the arrow
            finished = self.oTimer.update()
            if finished:
                self.oTimer.stop()
                # Choose a move
                if len(self.legalMovesList) == 1:
                    self.moveRow, self.moveCol = self.legalMovesList[0]  # only move available

                # Call different function for different levels
                elif self.computerSmartness == COMPUTER_LEVEL_BEGINNER:
                    self.moveRow, self.moveCol = chooseComputerMoveBeginner(self.legalMovesList)

                self.state = STATE_TAKE_MOVE

        elif self.state == STATE_THINKING_REAL:
            self.oView.circularArrowRotate(10)

            if self.multiProcessQueue.qsize() != 0:  # When a msg is in the queue
                # retrieve the move
                rowColTuple = self.multiProcessQueue.get()  # get the move stored in the queue
                self.moveRow, self.moveCol = rowColTuple  # split up
                #print('Cell chosen was:', self.moveRow, self.moveCol)

                self.generateMoveProcess.kill()
                self.state = STATE_TAKE_MOVE


        elif self.state == STATE_TAKE_MOVE:
            self.gameBoard, self.flipList = self.oModel.makeMove(self.moveRow, self.moveCol)
            self.gameMovesList.append((self.turn, self.moveRow, self.moveCol))
            self.oView.decrementTokenCount()
            self.soundComputerBlip.play()
            self.oView.circularArrowShow(False)
            self.oView.highlightMove(self.moveRow, self.moveCol)
            self.oView.setBoardData(self.gameBoard)
            self.oView.clearLegalMoves()
            self.oView.startFlipAnimation(self.moveRow, self.moveCol)
            self.doneFlippingOneToken = True  #  starting condition for animation
            self.state = STATE_ANIMATE_FLIP


        elif self.state == STATE_ANIMATE_FLIP:
            if self.doneFlippingOneToken:
                rowColNextToken = self.flipList.pop(0)
                self.rowToken, self.colToken = rowColNextToken
                self.oView.startFlipAnimation(self.rowToken, self.colToken)

            self.doneFlippingOneToken = self.oView.updateFlipAnimation()  
            if self.doneFlippingOneToken:   # True if this animation is over
                self.oModel.setPieceInGameBoard(self.rowToken, self.colToken, self.turn)
                whiteScore, blackScore = self.oModel.getGameScores()
                self.oView.showScores(blackScore, whiteScore)

                if self.flipList == []:  # Finished all token animations
                    self.gameBoard = self.oModel.getGameBoard()
                    self.oView.setBoardData(self.gameBoard)
                    self.state = STATE_START_MOVE

            self.homeButton.enable()
            self.restartButton.enable()
            self.quitButton.enable()

    def playRandomApplauseSound(self):
        applauseSound = random.choice(self.soundApplauseList)
        applauseSound.play()

    def handleGameOver(self, blackScore, whiteScore):
        highScoresDataDict = self.request(SCENE_HIGH_SCORES,
                                          {'requestID': HIGH_SCORES_DATA, 'level': self.level})
        self.highestScore = highScoresDataDict['highestScore']
        self.lowestScore = highScoresDataDict['lowestScore']


        if self.gameMode == HUMAN_VS_COMPUTER:
            if blackScore > whiteScore:
                self.oView.setMessageText(f'You win: {blackScore} to {whiteScore}!')
                self.playRandomApplauseSound()
                playerWins = True

            elif blackScore < whiteScore:
                self.oView.setMessageText(f'The computer wins: {whiteScore} to {blackScore}!')
                self.soundComputerWins.play()  # May want to replace this sound
                playerWins = False

            else:  # tie
                self.oView.setMessageText(f"It's a tie: {blackScore} to {whiteScore}!")
                self.soundTieGame.play()
                playerWins = False

            if playerWins:
                if blackScore > self.lowestScore:
                    self.offerToUpdateHighScores(HUMAN_VS_COMPUTER, blackScore, whiteScore, 'BLACK')
                else:
                    theText = 'You won ... but your score is too low to get on the \nhigh scores list.  Try again.'
                    ok = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo='HighScores', locX=200, locY=200)
                    if not ok:  # go to high scores, just to show
                        self.goToScene(SCENE_HIGH_SCORES,
                                       {'previousScene': SCENE_PLAY, 'mode':self.gameMode, 'level': self.level, 'new high':False,
                                        'blackScore': blackScore, 'whiteScore': whiteScore,
                                        'winnerColor': 'BLACK', 'gameMovesList': self.gameMovesList})
            else:
                theText = ("You did not win, so your score will not be added to the \n" +
                                 "high scores list.  Give it another try.")
                ok = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo='HighScores', locX=200, locY=200)
                if not ok:  # go to high scores, just to show
                    self.goToScene(SCENE_HIGH_SCORES,
                                   {'previousScene': SCENE_PLAY, 'mode':self.gameMode, 'level': self.level, 'new high': False,
                                    'blackScore': blackScore, 'whiteScore': whiteScore,
                                    'winnerColor': 'WHITE', 'gameMovesList': self.gameMovesList})
        else:    # HUMAN_VS_HUMAN:
            if blackScore == whiteScore:  # tie
                self.soundTieGame.play()
                theText = f"It was a tie: {blackScore} to {whiteScore}!  \nNeither player gets added to the high scores list."
                dontCare = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo=None, locX=200, locY=200)

            else:  # Winner
                if blackScore > whiteScore:
                    winnerColor = 'BLACK'
                    self.oView.setMessageText(f'BLACK wins: {blackScore} to {whiteScore}!')
                    if blackScore > self.lowestScore:
                        addToHighScores = True
                        self.playRandomApplauseSound()
                    else:
                        addToHighScores = False

                else:   # blackScore < whiteScore:
                    winnerColor = 'WHITE'
                    self.oView.setMessageText(f'WHITE wins: {whiteScore} to {blackScore}!')
                    if whiteScore > self.lowestScore:
                        addToHighScores = True
                        self.playRandomApplauseSound()
                    else:
                        addToHighScores = False

                if addToHighScores:
                    self.offerToUpdateHighScores(HUMAN_VS_HUMAN, blackScore, whiteScore, winnerColor)
                else:
                    theText = "This score is too low to get on the high scores list."
                    ok = showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo='HighScores', locX=200,
                                               locY=200)
                    if not ok:  # go to high scores, just to show
                        self.goToScene(SCENE_HIGH_SCORES,
                                       {'previousScene': SCENE_PLAY, 'mode':self.gameMode, 'level': self.level, 'new high': False,
                                        'blackScore': blackScore, 'whiteScore': whiteScore,
                                        'winnerColor': winnerColor, 'gameMovesList': self.gameMovesList})

        self.oView.setTurn(None)  # gray out both score boxes
        self.state = STATE_GAME_OVER

    def offerToUpdateHighScores(self, mode, blackScore, whiteScore, winnerColor):
        if mode == HUMAN_VS_COMPUTER:
            dialogText = 'Congrats, this score qualifies you for the high scores list!'
            dialogText = dialogText + \
                            '\nDo you want add your name to the list?'

        else: # HUMAN_VS_HUMAN
            dialogText = f"Congrats, this score qualifies {winnerColor} for the high scores list!\n"
            dialogText = dialogText + \
                         "Do you want add the winner's name to the list?"
        result = showCustomYesNoDialog(self.window, dialogText, 'yes', 'no')

        if result:  # navigate
            self.goToScene(SCENE_HIGH_SCORES,
                           {'previousScene': SCENE_PLAY, 'mode':self.gameMode, 'level': self.level, 'new high':True,
                            'blackScore': blackScore, 'whiteScore': whiteScore,
                            'winnerColor': winnerColor, 'gameMovesList': self.gameMovesList})

    def draw(self):
        self.window.fill(BACKGROUND_COLOR)
        self.oView.draw()
        self.homeButton.draw()
        self.quitButton.draw()
        self.levelText.draw()
        self.restartButton.draw()

