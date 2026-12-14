#s007AMACEaction.py
import pj
import pjTkInter as tk
import pjThreeDim as pj3d
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.errToFile()
lse.setProjectName("TutorialSeason003")
####
####tk.updateMainLabel("AMACE, All Men Are Created Equal.")
####tk.title("AMACE, All Men Are Created Equal.")
tk.removeAllFromCanvas()
####
import os
import shutil
import math
import random
#### set Camera Position;;
pj3d.setCameraConstraintLookAt("camera", "fox")
pj3d.setPosition("camera",4.5,0.53,36) ##
####
pj3d.createFloor("floor",
   0,-0.01,0, ## 'y' Needs Minus Value;
   0,255,0,123) ##Green;Alpha255;
srcAbsPath=lse.bundleAppPath + \
  "/PeterJohnImages/stoneWall_00120.jpg"
pj3d.setMaterial("floor",srcAbsPath)
####
pj3d.setPhysicsBodyStatic("fox",1,4,0)##Static(catergory,contactTest,collision);
####
pj3d.setPhysicsBodyStatic("floor",2,0,0)##Static(catergory,contactTest,collision);
#### Light;;
pj3d.setPosition("omniLight",0,4,0)##MakeGreenFloor;
pj3d.setLightIntensity("omniLight",4000)##MakeGreenFloor;
####
pj3d.setPosition("ambientLight",0,-2,0)
pj3d.setLightIntensity("ambientLight",3000)##MakeGreenFloor;
pj3d.setColor("ambientLight",192,77,0,255) ##Yellow
####
pj.changeTitleLabelToReplMode()
sound.setTouchesEndedOn() ##
tk.setTitleLabelBgColor(1,2,3,0) ##
pj3d.changePortRaitGamePadToThreeDimMode() ##set PortRaitGamePad To ThreeDim;;
####
from pjAMACEactionCameraAngle import pjAMACEactionCameraAngleClass
ca = pjAMACEactionCameraAngleClass()
ca.speed = 0.1 ##YassunAdd;2026-0223;
tk.bindKeyPressFunction("TutorialSeason003:s007AMACEaction.ca.keyPress")

tk.bindButtonFunction("TutorialSeason003:s007AMACEaction.ca.button")

tk.bindMotionFunction("TutorialSeason003:s007AMACEaction.ca.motion")

tk.bindMotionRightFunction("TutorialSeason003:s007AMACEaction.ca.motionRight")

tk.bindMotionCanvasFunction("TutorialSeason003:s007AMACEaction.ca.motionCanvas")

tk.startTimerFunctionAfter("TutorialSeason003:s007AMACEaction.ca.gameLoop", ca.speed)

pj3d.bindContactFunction("TutorialSeason003:s007AMACEactionca.contact")
