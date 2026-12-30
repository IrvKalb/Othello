# HighScores scene

# This scene shows all the high scores for all four levels and human vs human.
# It is reachable from both the Home scene and the Play scene.
# If it is reached from the Play scene, then the Play scene may send in
#     the new high score and allow it to be added to the list.
# If it is reached from the Home scene, then it just shows the existing high scores.

import pygwidgets
import pyghelpers
from Dialogs import *
from pygame.locals import *
from HighScoresData import *
from BoardFunctions import *
from datetime import datetime

class SceneHighScores(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window
        self.oHighScoresData = HighScoresData(self.window)

        self.oTitle = pygwidgets.DisplayText(self.window, (0, 45),
                                                   "Winning High Scores", justified='center', width=STATS_WIDTH + PLAYABLE_AREA_WIDTH,
                                                   fontSize=44, fontName='Helvetica',
                                                   textColor=BLACKISH)

        self.oWhiteToBlack = pygwidgets.Image(self.window, (140, 100), 'images/HighScoresImages/blackToWhite.png')

        self.oBlackToWhite = pygwidgets.Image(self.window, (140, 630), 'images/HighScoresImages/whiteToBlack.png')

        self.oScoresWinnerField = pygwidgets.DisplayText(self.window,(155, 270), '',
                                                  textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                  width=40, justified='right')
        self.oTo = pygwidgets.DisplayText(self.window,(200, 270),  value=(10 * 'to\r'),
                                                    textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                    width=30, justified='right')
        
        self.oScoresLoserField = pygwidgets.DisplayText(self.window,(230, 270), '',
                                                  textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                  width=40, justified='right')

        self.oNamesField = pygwidgets.DisplayText(self.window, (295, 270), '',
                                                 textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                 width=380, justified='left')

        self.oDateField = pygwidgets.DisplayText(self.window, (690, 270), '',
                                                 textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                 width=146, justified='right')

        self.resetLevelButton = pygwidgets.CustomButton(self.window,
                                                 (275, 542),
                                                up='images/buttons/resetLevelUp.png',
                                                 down='images/buttons/resetLevelDown.png',
                                                 over='images/buttons/resetLevelOver.png',
                                                 #disabled='images/buttons/resetLevelDisabled.png'
                                                 )

        self.resetAllButton = pygwidgets.CustomButton(self.window,
                                                 (540, 542),
                                                up='images/buttons/resetAllUp.png',
                                                down='images/buttons/resetAllDown.png',
                                                over='images/buttons/resetAllOver.png',
                                                # disabled='images/buttons/resetAllDisabled.png'
                                                 )

        self.homeButton = pygwidgets.CustomButton(self.window,
                                                 (5, 720),
                                                 up='images/buttons/homeUp.png',
                                                 down='images/buttons/homeDown.png',
                                                 over='images/buttons/homeOver.png',
                                                 disabled='images/buttons/homeDisabled.png',
                                                  enterToActivate=True)

        self.playAgainButton = pygwidgets.CustomButton(window, (275, 720),
                                                  up='images/buttons/playAgainUp.png',
                                                  over='images/buttons/playAgainOver.png',
                                                  down='images/buttons/playAgainDown.png',
                                                  disabled='images/buttons/playAgainDisabled.png')

        self.writeLogButton = pygwidgets.CustomButton(window, (540, 720),
                                                  up='images/buttons/writeLogUp.png',
                                                  over='images/buttons/writeLogOver.png',
                                                  down='images/buttons/writeLogDown.png',
                                                  disabled='images/buttons/writeLogDisabled.png')

        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png')

        self.oBeginner = pygwidgets.CustomRadioButton(window, (145, 190), 'Level',
                                                      'images/highScoresImages/beginnerOn.png',
                                                      'images/highScoresImages/beginnerOff.png',
                                                       value=True)
        self.oAmateur = pygwidgets.CustomRadioButton(window, (285, 190), 'Level',
                                                    'images/highScoresImages/amateurOn.png',
                                                    'images/highScoresImages/amateurOff.png')
        self.oAverage = pygwidgets.CustomRadioButton(window, (425, 190), 'Level',
                                                    'images/highScoresImages/averageOn.png',
                                                    'images/highScoresImages/averageOff.png')
        self.oExpert = pygwidgets.CustomRadioButton(window, (565, 190), 'Level',
                                                 'images/highScoresImages/expertOn.png',
                                                 'images/highScoresImages/expertOff.png')
        self.oHumans = pygwidgets.CustomRadioButton(window, (715, 190), 'Level',
                                                 'images/highScoresImages/humansOn.png',
                                                 'images/highScoresImages/humansOff.png')

        self.mode = HUMAN_VS_COMPUTER
        self.level = COMPUTER_LEVEL_BEGINNER
        self.levelToShow = self.level
        self.showData()

    def enter(self, dataDict):
        # This scene can be navigated to in two different ways:
        # The dataDict always contains the scene where we came from and the currentLevel
        # If the previous scene is the Play scene, then the dataDict also contains:
        # 'newHigh' which is True or False, the black and white score, and the winner color
        self.previousScene = dataDict['previousScene']
        self.mode = dataDict['mode']  # HUMAN_VS_COMPUTER or HUMAN_HUMAN
        self.level = dataDict['level']  # so we can return to the same level
        self.levelToShow = self.level  # The level that is currently being displayed in the high scores

        if self.levelToShow == COMPUTER_LEVEL_BEGINNER:
            self.oBeginner.setSelectedRadioButton()
        elif self.levelToShow == COMPUTER_LEVEL_AMATEUR:
            self.oAmateur.setSelectedRadioButton()
        elif self.levelToShow == COMPUTER_LEVEL_AVERAGE:
            self.oAverage.setSelectedRadioButton()
        elif self.levelToShow == COMPUTER_LEVEL_EXPERT:
            self.oExpert.setSelectedRadioButton()
        elif self.levelToShow == HUMAN_HUMAN:
            self.oHumans.setSelectedRadioButton()

        if self.previousScene == SCENE_HOME:
            self.writeLogButton.disable()  # Nothing to write out
            self.playAgainButton.disable()
        elif self.previousScene == SCENE_PLAY:    # Coming from the Play Scene.
            self.gameMovesList = dataDict['gameMovesList']
            self.blackScore = dataDict['blackScore']
            self.whiteScore = dataDict['whiteScore']
            self.winnerColor = dataDict['winnerColor']
            self.newHigh = dataDict['new high']  # True or False
            self.mode = dataDict['mode']  # HUMAN_VS_COMPUTER or HUMAN_HUMAN
            self.TESTING_LEVEL = dataDict['level']  # The level that was just played
            self.writeLogButton.enable()
            self.playAgainButton.enable()

            if self.newHigh:   # Allow player to record the score
                if self.mode == HUMAN_HUMAN:
                    if self.winnerColor == 'BLACK':
                        self.winningScore = self.blackScore
                        self.losingScore = self.whiteScore
                    else:  # switch winner and loser scores for display purposes
                        self.winningScore = self.whiteScore
                        self.losingScore = self.blackScore

                else:  # HUMAN vs COMPUTER
                    self.winningScore = self.blackScore
                    self.losingScore = self.whiteScore

                self.showData()
                self.draw()  # draw before showing dialog

                if self.mode == HUMAN_HUMAN:
                    dialogQuestion = (f"To record {self.winnerColor}'s winning score of {self.winningScore} to {self.losingScore},\n" +
                                         'please enter the name of the winning player:')

                else:  # HUMAN vs COMPUTER
                    dialogQuestion = (f'To record your score of {self.winningScore}  to {self.losingScore},\n' +
                                         'please enter your name:')
                playerName = showCustomAnswerDialog(self.window,
                                                                            dialogQuestion, 'add', 'noThanks',
                                                                            locY=400)
                if playerName is not None:
                    # Add user and score to high scores
                    if playerName == '':
                        playerName = 'Anonymous'
                    self.oHighScoresData.addHighScore(self.level, self.winningScore, self.losingScore, playerName)

        # Show all the data for the current level
        self.showData()

    def showData(self):
        # Get the scores, names, and date and show them in the fields
        winScoresList, loseScoresList, namesList, datesList = self.oHighScoresData.getData(self.levelToShow)
        self.oScoresWinnerField.setValue(winScoresList)
        self.oScoresLoserField.setValue(loseScoresList)
        self.oNamesField.setValue(namesList)
        self.oDateField.setValue(datesList)


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:

            if self.quitButton.handleEvent(event):
                self.quit()

            elif self.homeButton.handleEvent(event):
                self.goToScene(SCENE_HOME)

            elif self.playAgainButton.handleEvent(event):
                dataDict = {'mode': self.mode, 'level': self.level}
                self.goToScene(SCENE_PLAY, dataDict)

            elif self.writeLogButton.handleEvent(event):
                self.writeLogButton.disable()  # Only allow to write the log file once per game
                self.writeLogFile(self.blackScore, self.whiteScore, self.winnerColor)

            elif self.resetLevelButton.handleEvent(event):
                dialogText = 'Are you sure you want to\nreset the HIGH SCORES for this level?'
                confirmed = showCustomYesNoDialog(self.window, dialogText, 'ok', 'cancel')
                if confirmed:
                    self.oHighScoresData.resetLevel(self.level)
                    self.showData()

            elif self.resetAllButton.handleEvent(event):
                dialogText = 'Are you sure you want to\nreset ALL the HIGH SCORES?'
                confirmed = showCustomYesNoDialog(self.window, dialogText, 'ok', 'cancel')
                if confirmed:
                    self.oHighScoresData.resetAll()
                    self.showData()

            elif self.oBeginner.handleEvent(event):
                self.levelToShow = COMPUTER_LEVEL_BEGINNER
                self.showData()

            elif self.oAmateur.handleEvent(event):
                self.levelToShow = COMPUTER_LEVEL_AMATEUR
                self.showData()

            elif self.oAverage.handleEvent(event):
                self.levelToShow = COMPUTER_LEVEL_AVERAGE
                self.showData()

            elif self.oExpert.handleEvent(event):
                self.levelToShow = COMPUTER_LEVEL_EXPERT
                self.showData()

            elif self.oHumans.handleEvent(event):
                self.levelToShow = HUMAN_HUMAN
                self.showData()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == K_q:
                    self.quit()

                if event.key == pygame.K_p:
                    dataDict = {'mode': self.mode, 'level': self.level}
                    self.goToScene(SCENE_PLAY)


    # Write out all relevant information about the game that was just played
    def writeLogFile(self, nBlacks, nWhites, winningColor):
        fullDateTime = datetime.now()
        formattedDate = fullDateTime.strftime("%Y-%m-%d")
        formattedTime = fullDateTime.strftime("%H:%M")
        outputText = f'Log of game played at {formattedTime} on {formattedDate}  \n\n'
        if self.level == HUMAN_HUMAN:
            outputText = outputText + 'Game Type:  Human vs Human \n\n'
        else:
            outputText = outputText + 'Game Type:  Human vs Computer \n'
            outputText = outputText + f'Difficulty Level:  {self.level} \n\n'

        # Starting tokens
        outputText = outputText + 'Black:  E4\n' + 'White:  D4\n' + 'Black:  D5\n' + 'White:  E5\n' + '--------------\n'
        for move in self.gameMovesList:
            turn, row, col = move  # unpack three values
            if turn == WHITE:
                color = 'White:  '
            else:
                color = 'Black:  '
            move = color + rowColToGameCoords(row, col) + '\n'
            outputText = outputText + move


        if winningColor == 'BLACK':
            result = f'Black won with a score of {nBlacks} to {nWhites}    '
        elif winningColor == 'WHITE':
            result = f'White won with a score of {nWhites} to {nBlacks}    '
        else:
            result = f'It was a tie with a score of {nBlacks} to {nWhites}    '

        outputText = outputText + '\n\n' + result

        # Write out to file
        baseName = 'OthelloLog_'
        counter = 0
        # Find the first file name OthelloLog_XX that doesn't exist yet
        while True:
            fullFileName = baseName + str(counter) + '.txt'
            if fileExists(fullFileName):
                counter = counter + 1  # exists, skip
            else:
                writeFile(fullFileName, outputText)
                break

        dialogText = ('The game history has been written as ' + fullFileName + '\n' +
                      '(Please be sure to delete any unneeded log files.)')

        dontCare = showCustomYesNoDialog(self.window, dialogText, baseYes='OK',
                                         baseNo=None, locX=200, locY=300)

    def draw(self):
        self.window.fill(GREENISH)
        pygame.draw.rect(self.window, (246, 247, 251), (145, 260, 709, 355))
        self.oWhiteToBlack.draw()
        self.oBlackToWhite.draw()
        self.oTitle.draw()

        self.oBeginner.draw()
        self.oAmateur.draw()
        self.oAverage.draw()
        self.oExpert.draw()
        self.oHumans.draw()
        self.oScoresWinnerField.draw()
        self.oTo.draw()
        self.oScoresLoserField.draw()
        self.oNamesField.draw()
        self.oDateField.draw()
        self.resetLevelButton.draw()
        self.resetAllButton.draw()

        self.quitButton.draw()
        self.playAgainButton.draw()
        self.writeLogButton.draw()
        self.homeButton.draw()

    def respond(self, dataDict):
        requestID = dataDict['requestID']
        if requestID == HIGH_SCORES_DATA:
            # Request from Play scene for the high score
            # Build a dictionary and return it to the Play scene
            level = dataDict['level']
            highestScore, lowestScore = self.oHighScoresData.getHighestAndLowestScore(level)
            return {'highestScore':highestScore, 'lowestScore':lowestScore}
        else:
            raise NotImplementedError('HighScores does not know about the requestID ' + requestID)
