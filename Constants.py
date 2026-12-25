#
# Constants used by multiple scenes
#

import math
import pygame
import os

# For development only:
global gRandomizeEqualMoves
gRandomizeEqualMoves = True  ### FOR TESTING REPEATABILITY  EVENTUALLY SET TO True ###
gEnableMinimaxDebugOutput = False  ### FOR TESTING: (detailed output) EVENTUALLY SET TO False ###

#global gUseAlphaBeta
#gUseAlphaBeta = False  ### FOR TESTING REPEATABILITY  EVENTUALLY SET TO True ###

# Scene keys:
SCENE_CHOOSE = 'choose'
SCENE_PLAY = 'play'
SCENE_HIGH_SCORES = 'high scores'
SCENE_RULES = 'rules'
SCENE_ABOUT = 'about'
HIGH_SCORES_DATA = 'high scores data'

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 800

HUMAN_VS_HUMAN = 'Human vs Human'
HUMAN_VS_COMPUTER = 'Human vs Computer'

COMPUTER_LEVEL_BEGINNER = 'Beginner'
COMPUTER_LEVEL_AMATEUR = 'Amateur'
COMPUTER_LEVEL_AVERAGE = 'Average'
COMPUTER_LEVEL_EXPERT = 'Expert'
HUMAN_HUMAN = 'Human'

# How many moves to look ahead at these levels
DEPTH_DICT = {COMPUTER_LEVEL_AMATEUR: 2,
                        COMPUTER_LEVEL_AVERAGE: 4,
                        COMPUTER_LEVEL_EXPERT: 6}

WHITE = 'W'
BLACK = 'B'
EMPTY = 'E'

WHITE_TEXT = (255, 255, 255)
BLACK_TEXT = (0, 0, 0)
BACKGROUND_COLOR = (0, 0, 0)

BOARD_STATUS_OK = 'ok'
BOARD_STATUS_GAME_OVER = 'game over'
BOARD_STATUS_SWITCH_TURN = 'no moves for this player'
BOARD_STATUS_NO_MORE_MOVES = 'no more moves'
BOARD_NROWS = 8  # number of rows
BOARD_NCOLS = 8  # number of columns
BOARD_NSQUARES = BOARD_NROWS * BOARD_NCOLS

ALL_DIRECTIONS = ((0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1))

SQUARE_VALUES_GRID = (
    (100,   1,  25,  25,  25,  25,   1, 100),
    (    1,   0,  10,  10,  10,  10,   0,     1),
    (  25,   5,  20,  20,  20,  20,   5,   25),
    (  25,   5,  20,  20,  20,  20,   5,   25),
    (  25,   5,  20,  20,  20,  20,   5,   25),
    (  25,   5,  20,  20,  20,  20,   5,   25),
    (    1,   0,    5,    5,    5,    5,   0,     1),
    (100,   1,  25,  25,  25,  25,   1, 100))

TOTAL_WEIGHT = 0
for rowWeights in SQUARE_VALUES_GRID:
    for weight in rowWeights:
        TOTAL_WEIGHT += abs(weight)
assert TOTAL_WEIGHT > 0, f'{TOTAL_WEIGHT=}'  # DEBUGGING

SIGN_PER_COLOR = {
    WHITE: 1,
    EMPTY: 0,
    BLACK: -1,
}

# Indexes of all corners
CORNERS_TUPLES = ((0,0), (0,7), (7,0), (7,7))
# Indexes of all squares surrounding the corners
CORNERS_SURROUNDINGS_DICT = {(0,0): ((0,1), (1,1), (1,0)),
                                                    (0,7): ((0,6), (1,6), (1,7)),
                                                    (7,0): ((6,0), (6,1), (7,1)),
                                                    (7,7): ((7,6), (6,6), (6,7))}
#Indexes of all squares diagonal from the corners
CORNERS_DIAGONAL_TUPLES = {(0,0):(1,1),
                                                    (0,7):(1,6),
                                                    (7,0):(6,1),
                                                    (7,7):(6,6)}
# Indexes of all squares that are horizontal or vertical from the corners
CORNERS_HV_NEIGHBORS_DICT = {(0,0): ((0,1), (1,0)),
                                                    (0,7): ((0,6), (1,7)),
                                                    (7,0): ((6,0), (7,1)),
                                                    (7,7): ((7,6), (6,7))}


VALUE_AVOID_SQUARE = -10000  # For diagonals from an open corner
VALUE_AVOID_SQUARE_HALF = VALUE_AVOID_SQUARE // 2  # For H and V from open corner
NOT_CORNER_NEIGHBOR = 0

EVAL_MIN = -math.inf
EVAL_MAX = math.inf

OPPOSITE_COLOR = {
    BLACK: WHITE,
    WHITE: BLACK,
}

CURRENT_LEVEL = 'current level'
ALL_LEVELS = 'all levels'


N_HIGH_SCORES = 10  # number of high scores to keep

PLAYABLE_AREA_WIDTH = 740
PLAYABLE_AREA_HEIGHT = 740
STATS_WIDTH = 288

BLACKISH = (1 , 1, 1)
GREENISH = (1, 128, 1)

OTHELLO_FOLDER = pygame.system.get_pref_path('FurryPants', 'Othello')
if not os.path.isdir(OTHELLO_FOLDER):
    os.mkdir(OTHELLO_FOLDER)

LOG_WRITER_REF = 'reference to log writer object'

### EXPERIMENTAL - no longer used

#STATS_Y = 0
#STATS_HEIGHT = 100
#BUTTON_AREA_HEIGHT = 60
#BUTTON_AREA_WIDTH = 287

#STATS_TOP_ROW_Y = STATS_Y + 1
#STATS_LEFT_Y = STATS_Y + 42
#STATS_DEAD_Y = STATS_Y + 65
#BUTTONS_RECT = pygame.Rect((STATS_WIDTH + PLAYABLE_AREA_WIDTH), 0,
#                           BUTTON_AREA_WIDTH, PLAYABLE_AREA_HEIGHT)
#BUTTONS_Y = PLAYABLE_AREA_HEIGHT + STATS_HEIGHT + 10

#GAME_BUTTONS_X = 830
#QUIT_BUTTON_Y = 680
#BLUE = (0, 0, 245)
#BLUEISH = (0, 0, 200)
#WHITEISH = (254, 254, 254)