# Rules scene

# This scene provides general information about the code of the game

import pygame
import pygwidgets
import pyghelpers
from pygame.locals import *
from Constants import *
import webbrowser



class SceneAbout(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window

        self.oTitle = pygwidgets.DisplayText(self.window, (0, 60),
                                                   'About', justified='center', width=STATS_WIDTH + PLAYABLE_AREA_WIDTH,
                                                   fontSize=44, fontName='Helvetica',
                                                   textColor=BLACKISH)

        aboutText = \
            "This game was written by Irv Kalb, Irv@furrypants.com\n" + \
            "(With thanks to Monte Davidoff for some help with the AI algorithm, and Kevin Flores with some artwork.)\n\n" + \
            "I developed this as a good demonstration of object-oriented programming - and because I enjoy the game.\n\n" + \
            "The code includes two free libraries; latest versions available for download from my github account:\n" + \
            "    pygwidgets - a library of GUI widgets for pygame\n" + \
            "    pyghelpers - helper classes for pygame, including a Scene Manager and a generic Scene base class\n\n" + \
            "The key source files are:\n" +\
            "    Main_Othello.py - small main program that instantiates all the scenes and the Scene Manager\n" +\
            "    SceneChoose.py - the start screen where you choose the 'smartness' level or human vs human \n" +\
            "    ScenePlay.py - the scene where the game is played\n" +\
            "    SceneHighScores.py - the scene where the high scores are displayed\n" +\
            "    SceneRules.py - the scene where the rules of the game are displayed\n" +\
            "    SceneAbout.py - this scene where information about the code is displayed\n" +\
            "    BoardFunctions.py - contains functions for making moves and managing the game board\n\n" +\
            "For details on the Scene Manager and Scenes, please see my YouTube video on managing multiple scenes.\n\n" +\
            "Beginner mode chooses a move based on a weighting table containing a value for each square.\n\n" +\
            "The other three levels use an artificial intelligence 'minimax' algorithm with alpha/beta cutoff, that differs\n" +\
            "in the depth of the look-ahead search tree: Amateur = 2, Average = 4, Expert = 6. It takes into account\n" +\
            "many factors including the number of tokens flipped for each possible move, stage of the game, etc. \n" +\
            "That code can be found in the file BoardFunctions.py. See the code of staticEvaluationFunction\n" +\
            "for more details.\n\n" +\
            "If you come up with improvements for the AI algorithm that make it play a more killer game, please let me know! \n\n"



        self.oAboutText = pygwidgets.DisplayText(self.window,(50, 164),  aboutText,
                                                    textColor=BLACKISH, fontSize=18, fontName='Helvetica',
                                                    width=900, justified='left')

        self.textRect = (40, 145, 920, 565)

        self.fppButton = pygwidgets.CustomButton(window, (454, 724),
                                                  up='images/fppSmall.png')

        self.backButton = pygwidgets.CustomButton(self.window,
                                                 (5, 720),
                                                 up='images/buttons/backUp.png',
                                                 down='images/buttons/backDown.png',
                                                 over='images/buttons/backOver.png',
                                                 enterToActivate=True)

        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png')


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:

            if self.fppButton.handleEvent(event):
                self.fppButton.setIdle()
                url = "http://www.furrypants.com/"
                webbrowser.open(url)   #, new=0, autoraise=True)

            elif self.quitButton.handleEvent(event):
                self.quit()

            elif self.backButton.handleEvent(event):
                self.goToScene(SCENE_CHOOSE)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == K_q:
                    self.quit()

    def draw(self):
        self.window.fill(GREENISH)

        pygame.draw.rect(self.window, (246, 247, 251), self.textRect)  # Black border
        pygame.draw.rect(self.window, (0, 0, 0), self.textRect, 3)  # White background
        self.oTitle.draw()
        self.oAboutText.draw()
        self.fppButton.draw()
        self.quitButton.draw()
        self.backButton.draw()

