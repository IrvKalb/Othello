# Rules scene

# This scene shows the rules of the game

import pygame
import pygwidgets
import pyghelpers
from pygame.locals import *
from Constants import *



class SceneRules(pyghelpers.Scene):
    def __init__(self, window):
        self.window = window

        self.oTitle = pygwidgets.DisplayText(self.window, (0, 60),
                                                   'Rules of Othello™', justified='center', width=STATS_WIDTH + PLAYABLE_AREA_WIDTH,
                                                   fontSize=44, fontName='Helvetica',
                                                   textColor=BLACKISH)

        rulesText = \
            "The object of the game is to have the majority of your color discs face up on the board at the end of the game.\n\n" + \
            "Black always moves first.\n\n" +\
            "A move consists of 'outflanking' your opponent's disc(s). To outflank means to place a disc on the board so\n" +\
            "that a row or rows of your opponent's disc(s) will be bordered at each end by a disc of your color. \n" +\
            "(A 'row' may be made up of one or more horizontal, vertical, or diagonal discs).\n" +\
            "All outflanked disc(s) will be flipped to your color.\n\n" +\
            "On your turn, if you cannot outflank at least one opposing disc, your turn is forfeited and your opponent moves\n" +\
            "again. However, if at least one move is available to you, there is no way to forfeit your turn. \n\n" +\
            "All possible moves are shown as hollow circles, with a count of how many discs will flip if that disc is chosen.\n\n" +\
            "All outflanked discs in any one move will be flipped, even if it is to the player's advantage not to flip them.\n\n" +\
            "Once a disc is placed on a square, it can never be moved to another square later in the game.\n\n" +\
            "When it is no longer possible for either player to move, the game is over. The player with the majority of their\n" +\
            "color showing is the winner.  A tie is possible.\n\n" +\
            "If the score is in the top ten for the current level, you will be given the option to add the winner's name to the\n" +\
            "high scores list.\n\n" +\
            "Note: It is possible for a game to end before all 64 squares are filled.\n\n\n" +\
            "(This is an adaptation of the rules in the Othello game distributed by Mattel. I have modified the wording for \n" +\
            "clarity and to apply to this computerized version)"
        self.oRulesText = pygwidgets.DisplayText(self.window,(50, 164),  rulesText,
                                                    textColor=BLACKISH, fontSize=18, fontName='Helvetica',
                                                    width=900, justified='left')

        self.textRect = (40, 145, 920, 565)

        self.homeButton = pygwidgets.CustomButton(self.window,
                                                 (5, 720),
                                                 up='images/buttons/homeUp.png',
                                                 down='images/buttons/homeDown.png',
                                                 over='images/buttons/homeOver.png',
                                                 enterToActivate=True)

        self.quitButton = pygwidgets.CustomButton(window, (830, 720),
                                                  up='images/buttons/quitUp.png',
                                                  over='images/buttons/quitOver.png',
                                                  down='images/buttons/quitDown.png')


    def handleInputs(self, eventsList, keyPressedList):
        for event in eventsList:

            if self.quitButton.handleEvent(event):
                self.quit()

            elif self.homeButton.handleEvent(event):
                self.goToScene(SCENE_HOME)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == K_q:
                    self.quit()


    def draw(self):
        self.window.fill(GREENISH)
        pygame.draw.rect(self.window, (246, 247, 251), self.textRect)  # Black border
        pygame.draw.rect(self.window, (0, 0, 0), self.textRect, 3)  # White homeground
        self.oTitle.draw()
        self.oRulesText.draw()

        self.quitButton.draw()
        self.homeButton.draw()

