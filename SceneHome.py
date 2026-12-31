# SCENE_HOME
#
# Presents the user with a choice between different levels of a human vs computer game,
# or play a human vs human game.
# The user can also go to the About, Rules, or High Scores scene just to look.
#
# Uses buttons and radio buttons from the "pygwidgets" library

import sys
from Constants import *
from BoardFunctions import writeFile, readFile, fileExists
import pygame
import pygwidgets
import pyghelpers


DATA_FILE_NAME = OTHELLO_FOLDER + 'Settings.txt'

class SceneHome(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window

        self.version = "Version 1.0, 2026-12-30"
        self.versionField = pygwidgets.DisplayText(self.window, (5, 5),
                                                   self.version, fontSize=16, textColor=WHITE_TEXT, justified='left')

        self.computerSmartness = self.getSettingsData()

        self.background = pygwidgets.Image(self.window, (0, 0), 'images/Othello-BKGRD.png')

        self.beginnerButton = pygwidgets.CustomRadioButton(self.window, (164, 326), "smartness",
                                                on='images/buttons/beginnerSelected.png', off='images/buttons/beginnerDeselected.png',
                                                value=(self.computerSmartness == COMPUTER_LEVEL_BEGINNER))
        self.amateurButton = pygwidgets.CustomRadioButton(self.window, (164, 396), "smartness",
                                                on='images/buttons/amateurSelected.png', off='images/buttons/amateurDeselected.png',
                                                value=(self.computerSmartness == COMPUTER_LEVEL_AMATEUR))
        self.averageButton = pygwidgets.CustomRadioButton(self.window, (164, 466), "smartness",
                                                on='images/buttons/averageSelected.png', off='images/buttons/averageDeselected.png',
                                                value=(self.computerSmartness == COMPUTER_LEVEL_AVERAGE))
        self.expertButton = pygwidgets.CustomRadioButton(self.window, (164, 536), "smartness",
                                                on='images/buttons/expertSelected.png', off='images/buttons/expertDeselected.png',
                                                value=(self.computerSmartness == COMPUTER_LEVEL_EXPERT))
        self.playButtonHC = pygwidgets.CustomButton(window, (192, 597),
                                                  up='images/buttons/playUp.png',
                                                  over='images/buttons/playOver.png',
                                                  down='images/buttons/playDown.png')
        self.playButtonHH = pygwidgets.CustomButton(window, (670, 597),
                                                    up='images/buttons/playUp.png',
                                                    over='images/buttons/playOver.png',
                                                    down='images/buttons/playDown.png')
        self.twoPeople = pygwidgets.Image(window, (630, 340), 'images/twoPeople.png')

        self.about = pygwidgets.CustomButton(window, (5, 720),
                                             up='images/buttons/aboutUp.png',
                                             over='images/buttons/aboutOver.png',
                                             down='images/buttons/aboutDown.png')
        self.rules = pygwidgets.CustomButton(window, (275, 720),
                                                   up='images/buttons/rulesUp.png',
                                                   over='images/buttons/rulesOver.png',
                                                   down='images/buttons/rulesDown.png')
        self.highScores = pygwidgets.CustomButton(window, (540, 720),
                                                  up='images/buttons/highScoresUp.png',
                                                  over='images/buttons/highScoresOver.png',
                                                  down='images/buttons/highScoresDown.png')
        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png')




    def getSettingsData(self):
        OK = True  # assume OK, unless something goes wrong

        if fileExists(DATA_FILE_NAME):
            try:
                computerSmartness = readFile(DATA_FILE_NAME)

                if not (computerSmartness in (COMPUTER_LEVEL_AMATEUR, COMPUTER_LEVEL_AVERAGE,
                                                               COMPUTER_LEVEL_BEGINNER, COMPUTER_LEVEL_EXPERT)):
                    OK = False   # data is messed up
                    print('Data in file is messed up ... resetting')

            except:  # error condition, use default
                OK = False  # Error reading the file

        else:  # file does not exist yet
            OK = False  # File does not exist

         # If anything went wrong, resort back to basics
        if not OK:
            computerSmartness = COMPUTER_LEVEL_BEGINNER  # Simplest computer algorithm
            writeFile(DATA_FILE_NAME, computerSmartness)
        return computerSmartness

    def writeSettingsFile(self):
        data = self.computerSmartness
        writeFile(DATA_FILE_NAME, data)

    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:
            if self.quitButton.handleEvent(event):
                pygame.quit()
                sys.exit()

            elif self.beginnerButton.handleEvent(event):
                self.computerSmartness = COMPUTER_LEVEL_BEGINNER
                self.writeSettingsFile()

            elif self.amateurButton.handleEvent(event):
                self.computerSmartness = COMPUTER_LEVEL_AMATEUR
                self.writeSettingsFile()

            elif self.averageButton.handleEvent(event):
                self.computerSmartness = COMPUTER_LEVEL_AVERAGE
                self.writeSettingsFile()

            elif self.expertButton.handleEvent(event):
                self.computerSmartness = COMPUTER_LEVEL_EXPERT
                self.writeSettingsFile()

            elif self.playButtonHC.handleEvent(event):
                self.mode = HUMAN_VS_COMPUTER
                self.writeSettingsFile()
                dataDict = {'mode': self.mode, 'level': self.computerSmartness}
                self.playButtonHC.setIdle()
                self.goToScene(SCENE_PLAY, dataDict)

            elif self.playButtonHH.handleEvent(event):
                self.mode = HUMAN_VS_HUMAN
                self.writeSettingsFile()
                dataDict = {'mode': self.mode, 'level': HUMAN_HUMAN}
                self.playButtonHH.setIdle()
                self.goToScene(SCENE_PLAY, dataDict)

            elif self.highScores.handleEvent(event):
                self.highScores.setIdle()
                self.goToScene(SCENE_HIGH_SCORES, {'previousScene': SCENE_HOME,
                                                   'mode':HUMAN_VS_COMPUTER, 'level':self.computerSmartness})

            elif self.rules.handleEvent(event):
                self.goToScene(SCENE_RULES)

            elif self.about.handleEvent(event):
                self.goToScene(SCENE_ABOUT)



    def draw(self):
        self.window.fill(BACKGROUND_COLOR)
        #self.boxWithRules.draw()
        self.background.draw()
        self.beginnerButton.draw()
        self.amateurButton.draw()
        self.averageButton.draw()
        self.expertButton.draw()
        self.twoPeople.draw()
        self.playButtonHC.draw()
        self.playButtonHH.draw()
        self.highScores.draw()
        self.quitButton.draw()
        self.rules.draw()
        self.about.draw()
        self.versionField.draw()

