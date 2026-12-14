#s005PILtest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason003")
lse.errToFile()
###
import os
lse.print("PYTHONHOME:"+os.environ.get("PYTHONHOME"))
lse.print("PYTHONPATH:"+os.environ.get("PYTHONPATH"))
lse.print("PATH:"+os.environ.get("PATH"))
###
tk.updateMainLabel("This Shows Now You Can Use PIL, Python Imaging Library, on PeterJohn V4. "
+"To ReStart, Button 'Four' .")
tk.title("PIL Stands for Python Imaging Library.")
###
try :
  noop=0 # replace with you Code.
  ###import numpy as np
  from PIL import Image as im
except Exception as e :
  lse.printExc(e)
###
from math import *
class pjPILtest :
  def __init__(self):
    try :
      self.initGame()
    except Exception as e :
      lse.printExc(e)
  ####
  def imod(self, x,y) :
    return int(fmod(x,y))
####
  def initGame(self) :
    ##self.srcAbsPath=lse.bundleAppPath + "/PeterJohnImages/" + ###"2023-0910-0830AM(Sun)pjThreeHundredLinesHero(960x240)(30x30).png"
    self.srcAbsPath=lse.bundleAppPath + "/PeterJohnImages/" + "2022-0325-0219PM(fWri) tmw_desert_spacing(265x199).png"
##"2022-0705-0257PM(Tues)keyBoardIcon(64x64)(gRay).png"
####"2022-0407-1135AM(Thurs)avoidFromEnemyFighter(64x64).png")
    self.destAbsPath=lse.sandBoxProjDirPath + "/images/" + "keyBoard(480x480).png"
    self.img1 = im.open(self.srcAbsPath)
    self.img1.save(self.destAbsPath)
    ####
    try :
      w = int(265/8)
      h = int(199/6)
      for i in range(0,6) :
        for j in range(0,8) :
          self.y1 = i * h
          self.x1 = j * w
          x2=self.x1+w
          y2=self.y1+h
          imCrop=self.img1.crop((self.x1,self.y1,x2,y2))
          destAbsPath2=lse.sandBoxProjDirPath + "/images/" +             f'img(30x30){i*8+j:02}.png'
          ##imCrop.resize((60,60))
          imCrop.save(destAbsPath2)
          tk.title(str(imCrop.size))
      ####
      self.i1=0
    except Exception as e :
      lse.printExc(e)
####
  def gameLoop(self) :
    try :
      ##w = int(265/8)
      ##h = int(199/6)
      w = 60
      h = 60
      if self.i1 <= 47 :
        i = int(self.i1/8)
        j = self.imod(self.i1,8)
        destAbsPath2=lse.sandBoxProjDirPath + "/images/" +           f'img(30x30){i*8+j:02}.png'
        tk.createSprite(f'spr{i*8+j:02}',
          destAbsPath2,
          w, h, 1,
        240,240,65000)
        tk.setPosition(f'spr{i*8+j:02}', (j + 0.5) * w, 480- (i + 0.5) * h )
        self.i1 += 1
    except Exception as e :
      lse.printExc(e)
  ####
  def keyPress(self, eventKeySym):
    pass
    ####tk.updateMainLabel("eventKeySym:" + eventKeySym)

  ####
  def button(self, eventNum):
    ####tk.updateMainLabel("eventNum:" + str(eventNum))
    if eventNum == 4 :
      self.i1=0
      tk.removeAllFromCanvas()
      self.initGame()
####
pilTest=pjPILtest()
####
tk.startTimerFunctionAfter("TutorialSeason003:s005PILtest.pilTest.gameLoop", 0.1)

tk.bindKeyPressFunction("TutorialSeason003:s005PILtest.pilTest.keyPress")

tk.bindButtonFunction("TutorialSeason003:s005PILtest.pilTest.button")
