#  Utilities

# This module allows the user to display a custom dialog box with two choices (typically yes/no),
# and a dialog box that allows the user to enter text (winner's name).

import pygwidgets
import pyghelpers
import pygame
import time
import os
import sys

def showCustomYesNoDialog(theWindow, theText, baseYes='ok', baseNo=None, locX=200, locY=200):
    # Dialog image is 600 by 160
    oDialogBackground = pygwidgets.Image(theWindow, (locX, locY),
                                            'images/dialogImages/dialog.png')
    oPromptDisplayText = pygwidgets.DisplayText(theWindow, (locX - 40, locY + 36),
                                            theText, width=680,
                                            justified='center', fontSize=28)

    if baseNo is None:
        oNoButton = None  # no button specified
    else:
        oNoButton = pygwidgets.CustomButton(theWindow, (locX + 30, locY + 102),
                                            'images/dialogImages/' + baseNo + 'Up.png',
                                            over='images/dialogImages/' + baseNo + 'Over.png',
                                            down='images/dialogImages/' + baseNo + 'Down.png')

    oYesButton = pygwidgets.CustomButton(theWindow, (locX + 425, locY  + 102),
                                            'images/dialogImages/' + baseYes + 'Up.png',
                                            over='images/dialogImages/' + baseYes + 'Over.png',
                                            down='images/dialogImages/' + baseYes + 'Down.png')

    choiceAsBoolean = pyghelpers.customYesNoDialog(theWindow,
                                            oDialogBackground, oPromptDisplayText,
                                            oYesButton, oNoButton)
    return choiceAsBoolean



def showCustomAnswerDialog(theWindow, theText, baseYes='ok', baseNo='cancel', locX=200, locY=200):

    oDialogBackground = pygwidgets.Image(theWindow, (locX, locY),
                                                'images/dialogImages/dialogAnswer.png')
    oPromptDisplayText = pygwidgets.DisplayText(theWindow, (locX - 30, locY + 30),
                                            theText, width=680,
                                            justified='center', fontSize=36)
    oUserInputText = pygwidgets.InputText(theWindow, (locX+158, locY + 105), '',
                                                fontSize=36, initialFocus=True, width=290)
    oNoButton = pygwidgets.CustomButton(theWindow, (locX + 30, locY + 150),
                                            'images/dialogImages/' + baseNo + 'Up.png',
                                            over='images/dialogImages/' + baseNo + 'Over.png',
                                            down='images/dialogImages/' + baseNo + 'Down.png')

    oYesButton = pygwidgets.CustomButton(theWindow, (locX + 450, locY  + 150),
                                            'images/dialogImages/' + baseYes + 'Up.png',
                                            over='images/dialogImages/' + baseYes + 'Over.png',
                                            down='images/dialogImages/' + baseYes + 'Down.png')
    userAnswer = pyghelpers.customAnswerDialog(theWindow,
                                                oDialogBackground,
                                                oPromptDisplayText, oUserInputText,
                                                oYesButton, oNoButton)
    return userAnswer



