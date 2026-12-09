# HighScores scene

# This scene shows all the high scores for all four levels and human vs human.
# It is reachable from both the Choose scene and the Play scene.
# If it is reached from the Play scene, then the Play scene will send in
#     the new high score and allow it to be added to the list.
# If it is reached from the Choose scene, then it just shows the existing high scores.

import pygwidgets
import pyghelpers
from Dialogs import *
from pygame.locals import *
from HighScoresData import *
from datetime import datetime

class SceneHighScores(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window
        self.oHighScoresData = HighScoresData(self.window)

        #fontNamex='fonts/Idigital-Medium.otf',
        self.oTitle = pygwidgets.DisplayText(self.window, (0, 45),
                                                   'High Scores', justified='center', width=STATS_WIDTH + PLAYABLE_AREA_WIDTH,
                                                   fontSize=44, fontName='Helvetica',
                                                   textColor=BLACKISH)

        self.oWhiteToBlack = pygwidgets.Image(self.window, (140, 100), 'images/HighScoresImages/blackToWhite.png')

        self.oBlackToWhite = pygwidgets.Image(self.window, (140, 630), 'images/HighScoresImages/whiteToBlack.png')

        self.oScoresWinnerField = pygwidgets.DisplayText(self.window,(160, 293), '',
                                                  textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                  width=40, justified='right')
        self.oTo = pygwidgets.DisplayText(self.window,(205, 293),  value=(10 * 'to\r'),
                                                    textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                    width=30, justified='right')
        
        self.oScoresLoserField = pygwidgets.DisplayText(self.window,(235, 293), '',
                                                  textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                  width=40, justified='right')

        self.oNamesField = pygwidgets.DisplayText(self.window, (305, 293), '',
                                                 textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                 width=380, justified='left')

        self.oDateField = pygwidgets.DisplayText(self.window, (690, 293), '',
                                                 textColor=BLACKISH, fontSize=28, fontName='Helvetica',
                                                 width=120, justified='right')


        self.backButton = pygwidgets.CustomButton(self.window,
                                                 (5, 720),
                                                 up='images/buttons/backUp.png',
                                                 down='images/buttons/backDown.png',
                                                 over='images/buttons/backOver.png',
                                                 disabled='images/buttons/backDisabled.png',
                                                  enterToActivate=True)

        self.resetLevelButton = pygwidgets.CustomButton(self.window,
                                                 (275, 720),
                                                up='images/buttons/resetLevelUp.png',
                                                 down='images/buttons/resetLevelDown.png',
                                                 over='images/buttons/resetLevelOver.png',
                                                 #disabled='images/buttons/resetLevelDisabled.png'
                                                 )

        self.resetAllButton = pygwidgets.CustomButton(self.window,
                                                 (540, 720),
                                                up='images/buttons/resetAllUp.png',
                                                down='images/buttons/resetAllDown.png',
                                                over='images/buttons/resetAllOver.png',
                                                # disabled='images/buttons/resetAllDisabled.png'
                                                 )

        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png')

        self.oBeginner = pygwidgets.CustomRadioButton(window, (150, 190), 'Level',
                                                      'images/highScoresImages/beginnerOn.png',
                                                      'images/highScoresImages/beginnerOff.png',
                                                       value=True)
        self.oAmateur = pygwidgets.CustomRadioButton(window, (290, 190), 'Level',
                                                    'images/highScoresImages/amateurOn.png',
                                                    'images/highScoresImages/amateurOff.png')
        self.oAverage = pygwidgets.CustomRadioButton(window, (430, 190), 'Level',
                                                    'images/highScoresImages/averageOn.png',
                                                    'images/highScoresImages/averageOff.png')
        self.oExpert = pygwidgets.CustomRadioButton(window, (570, 190), 'Level',
                                                 'images/highScoresImages/expertOn.png',
                                                 'images/highScoresImages/expertOff.png')
        self.oHumans = pygwidgets.CustomRadioButton(window, (710, 190), 'Level',
                                                 'images/highScoresImages/humansOn.png',
                                                 'images/highScoresImages/humansOff.png')

        self.level = COMPUTER_LEVEL_BEGINNER
        self.showData()

    def enter(self, dataDict):
        # This can be called two different ways:
        # The dataDict always contains the scene to return to and the currentLevel
        # If the scene to return to is the Play scene, then the dataDict also contains the new high score and low score
        self.returnScene = dataDict['returnScene']
        self.level = dataDict['level']
        if self.level == COMPUTER_LEVEL_BEGINNER:
            self.oBeginner.setSelectedRadioButton()
        elif self.level == COMPUTER_LEVEL_AMATEUR:
            self.oAmateur.setSelectedRadioButton()
        elif self.level == COMPUTER_LEVEL_AVERAGE:
            self.oAverage.setSelectedRadioButton()
        elif self.level == COMPUTER_LEVEL_EXPERT:
            self.oExpert.setSelectedRadioButton()
        elif self.level == HUMAN_HUMAN:
            self.oHumans.setSelectedRadioButton()

        if self.returnScene == SCENE_PLAY:  # Record high score, if it is a new high
            newScoreWinValue = dataDict['blackScore']
            newScoreLoseValue = dataDict['whiteScore']
            if self.level == HUMAN_HUMAN:
                winningColor = 'black'
                if newScoreLoseValue > newScoreWinValue:  # Must switch values
                    newScoreWinValue, newScoreLoseValue = newScoreLoseValue, newScoreWinValue
                    winningColor = 'white'

            highestScore, lowestScore = self.oHighScoresData.getHighestAndLowestScore(self.level)
            if newScoreWinValue > lowestScore:
                # We have a new high score sent in from the Play scene
                self.showData()
                self.draw()  # draw before showing dialog
                if self.level == HUMAN_HUMAN:
                    dialogQuestion = (f"To record {winningColor}'s winning score of " +
                                         str(newScoreWinValue) + ' to ' + str(newScoreLoseValue) + ',\n' +
                                         'please enter the name of the winning player:')
                else:
                    dialogQuestion = ('To record your score of ' +
                                         str(newScoreWinValue) + ' to ' + str(newScoreLoseValue) + ',\n' +
                                         'please enter your name:')
                playerName = showCustomAnswerDialog(self.window,
                                                                            dialogQuestion, 'add', 'noThanks',
                                                                            locY=400)
                if playerName is not None:
                    # Add user and score to high scores
                    if playerName == '':
                        playerName = 'Anonymous'
                    self.oHighScoresData.addHighScore(self.level, newScoreWinValue, newScoreLoseValue, playerName)

        # Show all the data for the current level
        self.showData()

    def showData(self):
        # Get the scores, names, and times and show them in three fields
        winScoresList, loseScoresList, namesList, datesList = self.oHighScoresData.getData(self.level)
        self.oScoresWinnerField.setValue(winScoresList)
        self.oScoresLoserField.setValue(loseScoresList)
        self.oNamesField.setValue(namesList)
        self.oDateField.setValue(datesList)


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:

            if self.quitButton.handleEvent(event):
                self.quit()

            elif self.backButton.handleEvent(event):
                self.goToScene(self.returnScene)

            elif self.resetLevelButton.handleEvent(event):
                dialogText = 'Are you sure you want to\nRESET the HIGH SCORES for this level?'
                confirmed = showCustomYesNoDialog(self.window, dialogText, 'ok', 'cancel')
                if confirmed:
                    self.oHighScoresData.resetLevel(self.level)
                    self.showData()

            elif self.resetAllButton.handleEvent(event):
                dialogText = 'Are you sure you want to\nRESET ALL the HIGH SCORES?'
                confirmed = showCustomYesNoDialog(self.window, dialogText, 'ok', 'cancel')
                if confirmed:
                    self.oHighScoresData.resetAll()
                    self.showData()

            elif self.oBeginner.handleEvent(event):
                self.level = COMPUTER_LEVEL_BEGINNER
                self.showData()

            elif self.oAmateur.handleEvent(event):
                self.level = COMPUTER_LEVEL_AMATEUR
                self.showData()

            elif self.oAverage.handleEvent(event):
                self.level = COMPUTER_LEVEL_AVERAGE
                self.showData()

            elif self.oExpert.handleEvent(event):
                self.level = COMPUTER_LEVEL_EXPERT
                self.showData()

            elif self.oHumans.handleEvent(event):
                self.level = HUMAN_HUMAN
                self.showData()


            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == K_q:
                    self.quit()

                if event.key == pygame.K_p:
                    self.goToScene(SCENE_PLAY)

    def draw(self):
        self.window.fill(GREENISH)
        pygame.draw.rect(self.window, (246, 247, 251), (150, 260, 699, 350))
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

        self.quitButton.draw()
        self.resetLevelButton.draw()
        self.resetAllButton.draw()
        self.backButton.draw()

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
