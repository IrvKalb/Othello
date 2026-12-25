# Othello (Reversi)
#    by Irv Kalb      Irv@furrypants.com

# This is a small main program that instantiates all the Scenes and a Scene Manager
# and then hands control over to the Scene Manager.

#   Free download of the latest version of my key packages (used in this project)
#   from my github account:
#         https://github.com/IrvKalb/pygwidgets
#         https://github.com/IrvKalb/pyghelpers
#   Documentation is available at:
#         http://pygwidgets.readthedocs.io
#         http://pyghelpers.readthedocs.io

# This program uses concepts from my "pyghelpers" module
#     (which includes the SceneMgr)for managing scenes.
# The Scene Manager will call the current scene's handleEvent() and draw() methods,
# and  also handles switching between scenes.

# 1 - Import packages

import pygame
import pyghelpers
import sys
from Constants import *
from SceneChoose import *
from ScenePlay import *
from SceneHighScores import *
from SceneRules import *
from SceneAbout import *

# 2 - Define constants
FRAMES_PER_SECOND = 30

def main():
	# 3 - Initialize the world
	pygame.init()
	window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
	clock = pygame.time.Clock()

	# 4 - Load assets: image(s), sounds,  etc.

	# 5 - Initialize variables
	# Instantiate all scenes and store them into a dictionary
	scenesDict = {SCENE_CHOOSE: SceneChoose(window),
	                     SCENE_HIGH_SCORES: SceneHighScores(window),
			             SCENE_PLAY: ScenePlay(window),
	                     SCENE_RULES: SceneRules(window),
	                     SCENE_ABOUT: SceneAbout(window)}

	# Create the Scene Manager, passing in the scenes dict, and FPS
	# The Scene Manager will use the first scene as the starting scene,
	# and then run the main event loop for the active scene,
	# calling handleEvent() and draw() for the current scene.
	oSceneMgr = pyghelpers.SceneMgr(scenesDict, FRAMES_PER_SECOND)

	# Tell the scene manager to start running
	oSceneMgr.run()

if __name__ == '__main__':
	main()
