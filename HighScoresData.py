# HighScoresData class

 # This module contains all the functions dealing with reading, writing, and updating
 #  the high scores data file.  The data is stored in JSON format, and is a dictionary of lists.

from Constants import *
import sys
from os import mkdir, path
from pathlib import Path
import json
from Dialogs import *
import pygwidgets
from datetime import datetime

SCORES_FILENAME = 'OthelloScores.json'

class HighScoresData():
    """The data file is stored as a list of lists in JSON format.
    Each list is made up of a high score, a low score, a name, and a date, for each level:
        [[high score, low score, name, date], [high score, low score, name, date], [high score, low score, name, date] ...]
    In this class, all scores are kept in self.scoresList
    The list is kept in order of scores, highest to lowest.

    """
    def __init__(self, window):
        self.window = window

        self.BLANK_SCORES_DICT = {
            'level': COMPUTER_LEVEL_BEGINNER,
            COMPUTER_LEVEL_BEGINNER: N_HIGH_SCORES * [['--', '--', '--', '--']],
            COMPUTER_LEVEL_AMATEUR: N_HIGH_SCORES * [['--', '--', '--', '--']],
            COMPUTER_LEVEL_AVERAGE: N_HIGH_SCORES * [['--',  '--', '--', '--']],
            COMPUTER_LEVEL_EXPERT: N_HIGH_SCORES * [['--',  '--', '--', '--']],
            HUMAN_HUMAN: N_HIGH_SCORES * [['--',  '--', '--', '--']],
        }

        othelloFolder = pygame.system.get_pref_path('FurryPants', 'Othello')

        if not os.path.isdir(othelloFolder):
            mkdir(othelloFolder)
        self.oScoresFilePath = othelloFolder + SCORES_FILENAME

        # Try to open and load the scores from the data file
        try:
            fileHandle = open(self.oScoresFilePath, 'r')
        except FileNotFoundError:  # no file, set to blank scores and save
            self.resetAll()
        else:
            # File exists, load the scores from the JSON file
            data = fileHandle.read()
            fileHandle.close()
            try:
                self.scoresDict = json.loads(data)
            except:  # any exception while trying to convert from json
                theText = 'The SCORES data was corrupted.\nResetting to blank ...'
                showCustomYesNoDialog(self.window, theText, baseYes='ok', baseNo=None)
                self.resetAll()


    def addHighScore(self, level, newHighWinScore, newHighLoseScore, name):
        # Find the appropriate place to add the new high score
        # Sort in order of percentage calculated by: win score / (win score + lose score)
        placeFound = False
        levelDataList = self.scoresDict[level]
        newWinLosePct = float(newHighWinScore) / float(newHighWinScore + newHighLoseScore)

        for index, scoresNameDateList in enumerate(levelDataList):
            thisWinScore = scoresNameDateList[0]  # get the win score
            thisLoseScore = scoresNameDateList[1]
            if thisWinScore == '--':  # empty entry, insert here
                thisWinLossPct = 0  # treat empty entry as a score of 0
            else:
                thisWinLossPct = float(thisWinScore) / (float(thisWinScore) + float(thisLoseScore))
            if newWinLosePct > thisWinLossPct:
                # Insert into proper place, remove last entry
                oDateTime = datetime.now()
                formattedDate = oDateTime.strftime("%m-%d-%y")
                levelDataList.insert(index, [str(newHighWinScore), str(newHighLoseScore), name, formattedDate])
                levelDataList.pop(N_HIGH_SCORES)
                placeFound = True
                break
        if not placeFound:
            return  # score does not belong in the list

        # Save the updated scores
        self.saveScores()


    def resetLevel(self, level):
        self.scoresDict[level] = self.BLANK_SCORES_DICT[level].copy()
        self.saveScores()

    def resetAll(self):
        self.scoresDict = self.BLANK_SCORES_DICT.copy()
        self.saveScores()

    def saveScores(self):
        scoresAsJson = json.dumps(self.scoresDict)
        fileHandle = open(self.oScoresFilePath, 'w')
        fileHandle.write(scoresAsJson)
        fileHandle.close()


    def getData(self, level):
        winScoresList = []
        loseScoresList = []
        namesList = []
        datesList = []
        dataForLevel = self.scoresDict[level]
        for dataList in dataForLevel:
            # each sub list is made up of winning score, losing score, name, and date
            thisWinScore = dataList[0]
            thisLoseScore = dataList[1]
            thisName = dataList[2]
            thisDate = dataList[3]

            # Build up lists of winners, losers, names, and dates to return
            winScoresList.append(thisWinScore)
            loseScoresList.append(thisLoseScore)
            namesList.append(thisName)
            datesList.append(thisDate)

        return winScoresList, loseScoresList, namesList, datesList

    def getHighestAndLowestScore(self, level):
         dataListForLevel = self.scoresDict[level]  #
         # Element 0 is highest entry, element -1 is the lowest
         highestScoreDataList = dataListForLevel[0]
         lowestScoreDataList = dataListForLevel[-1]
         # Winner score is the first element in these lists
         highestScore = highestScoreDataList[0]
         lowestScore = lowestScoreDataList[0]
         try:     # Could be a (string) number or "--" if no score yet
            highestScore = int(highestScore)
         except:
            highestScore = 0
         try:    # Could be a (string) number or "--" if no score yet
            lowestScore = int(lowestScore)
         except:
            lowestScore = 0

         return highestScore, lowestScore
