#
# This module writes out the game log of moves as a text file
#

from Constants import *
from Dialogs import *
from BoardFunctions import *
from datetime import datetime

class LogWriter():
    def __init__(self, window):
        self.window = window
        self.gameMovesList = []
        self.gameOver = False

    def reset(self, difficultyLevel):
        self.difficultyLevel = difficultyLevel
        self.gameMovesList = []
        self.gameOver = False

    def recordMove(self, turn, row, col):
        self.gameMovesList.append((turn, row, col))

    def setGameOver(self):
        self.gameOver = True

    # Write out all relevant information about the game that was just played
    def writeFile(self, nWhites, nBlacks):
        fullDateTime = datetime.now()
        formattedDate = fullDateTime.strftime("%m/%d/%Y")
        formattedTime = fullDateTime.strftime("%H:%M")
        outputText = f'Log of game played at {formattedTime} on {formattedDate}  \n\n'
        outputText = outputText + f'   Difficulty Level:  {self.difficultyLevel} \n\n'

        # Starting tokens
        outputText = outputText + 'Black:  E4\n' + 'White:  D4\n' + 'Black:  D5\n' + 'White:  E5\n' + '----------------\n'
        for move in self.gameMovesList:
            turn, row, col = move  # unpack three values
            if turn == WHITE:
                color = 'White:  '
            else:
                color = 'Black:  '
            move = color + rowColToGameCoords(row, col) + '\n'
            outputText = outputText + move

        totals = f'Black: {nBlacks}      White: {nWhites}     '
        if self.gameOver:
            if nBlacks == nWhites:
                result = totals + 'It was a tie'
            elif nBlacks > nWhites:
                result = totals + 'Black won'
            else:
                result = totals + 'White won'
        else:
            result = 'Game not over.  ' + totals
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
                                         baseNo=None, locX=200, locY=200)
