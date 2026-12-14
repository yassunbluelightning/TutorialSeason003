#pjAMACEactionCameraAngle.py
import pj
import pjThreeDim as pj3d
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason003")
lse.errToFile()
####
import os
import math
import random
import sys ##setRecursionLimit;
from collections import deque ##YassunAdd;2026-0221;
import time ##for time.sleep();;; ##YassunAdd;2026-0223;
####
class pjAMACEactionCameraAngleClass :
  ####
  def __init__(self) :
    self.initGame()
  ####
  def create3dModel(self,mateFileName,daeFileName,meshName,modelName) :
    srcAbsPath1=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+mateFileName
    srcAbsPath2=lse.bundleAppPath + \
    "/PeterJohn.scnassets/"+daeFileName
    if not os.path.isfile( srcAbsPath1 ) :
      lse.print(f"doesNot Exist;{srcAbsPath1}")
      return
    if not os.path.isfile( srcAbsPath2 ) :
      lse.print(f"doesNot Exist;{srcAbsPath2}")
      return
    if os.path.isfile( srcAbsPath1 ) and os.path.isfile( srcAbsPath2 ) :
      pj3d.createSCNSceneWithFilePath(
        srcAbsPath2,
        meshName,
        modelName,0,0,0 )
    ####
    mi1,mi2,mi3,ma1,ma2,ma3 = pj3d.getBoundingBoxMinMax(modelName)
    ##lse.print(f"min;{mi1,mi2,mi3},\nmax;{ma1,ma2,ma3}")
    width = ma1 - mi1
    height = ma2 - mi2
    depth = ma3 - mi3
    ##lse.print(f"height;{height}")
    if height == 0 : ##Avoid DivisionByZero;Line65;
      height = 1
    ####
    pj3d.setScale(modelName,1/height,1/height,1/height)
  ####
  def putArmyAt(self,x,z) :
    self.create3dModel(self.mateList[2],self.daeList[2],
    "Mesh_0","army")
    pj3d.setPosition("army", 
    x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putEmperorAt(self,x,z) :
    self.create3dModel(self.mateList[4],self.daeList[4],
    "Mesh_0","emperor")
    pj3d.setPosition("emperor", 
    x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putEnemyAt(self,enemyName,x,z) :
    if enemyName == "army" :
      self.putArmyAt(x,z)
    elif enemyName == "emperor" :
      self.putEmperorAt(x,z)
  ####
  ####def moveEnemyAt(self,enemyName,x,z) :
  ####  pj3d.setPosition(enemyName, 
  ####  x * 3 + 1.5, 0.5, z * 3 + 1.5 )
  ####
  def putArkAt(self,x,z) :
    self.create3dModel(self.mateList[3],self.daeList[3],
      "Mesh_0","ark")
    pj3d.setPosition("ark", 
      x * 3 + 1.5, 0.5, z * 3 + 2.0 )
  ####
  def putBox(self,x,z) :
    pj3d.createBox(f"box-z{z:02}-x{x:02}",
      3,3,3,0.0, ## Height(2);
      x * 3 + 1.5, self.boxCenterHeight, z * 3 + 1.5,
      0,0,255,255) ##Blue;Alpha255;
    pj3d.setPhysicsBodyStatic(f"box-z{z:02}-x{x:02}",
      4,1,0)##Static(catergory,contactTest,collision)
  ####
  def playSE(self,fileName) :
    seSrcAbsPath=lse.bundleAppPath + \
    "/PeterJohnAudios/" + fileName
    if os.path.isfile( seSrcAbsPath ) :
        sound.playSoundEffects( seSrcAbsPath )
  ####
  def playBGM(self,fileName) :
    bgmSrcAbsPath=lse.bundleAppPath + \
    "/PeterJohnAudios/" + fileName
    if os.path.isfile( bgmSrcAbsPath ) :
      sound.prepareBgm( bgmSrcAbsPath )
      sound.playBGM()
  ####
  def stopBGM(self) :
    sound.stopBGM()
  ####
  def getZXfromModel(self,modelName ) :
    import math
    fx, fy, fz = pj3d.getPosition( modelName )
    z = math.floor( fz / 3 ) ##FromZero;
    x = math.floor( fx / 3 ) ##FromZero;
    return z,x
  ####
  def getZXfromFZFX(self,fz,fx) :
    import math
    z = math.floor( fz / 3 ) ##FromZero;
    x = math.floor( fx / 3 ) ##FromZero;
    return z,x
  ####
  def getFZFXfromZX(self,z,x) : ##YassunAdd;2026-0223;
    import math
    fz = z * 3 + 1.5
    fx =  x * 3 + 1.5
    return fz,fx
  ####
  def createText(self,modelName,str,x,y,z) :
    pj3d.createText(modelName, 
   str, 
   0.1, #extrusionDepth;
   0.4, #fontSize;
   x,y,z, ##centerPosition;
   255,0,0,255, ##Red;Alpha255;
   0,255,0,255, ##Green;Alpha255;
   0,0,255,255) ##Blue;Alpha255;
  ####
  def showText(self,s,x,z) : ##self.showText;toFind;YassunAdd;2026-0221;
    self.createText("text",
    s,
    x*3+1.5,1.7,z*3+1.5-3) ##YassunAdd;2026-0221;
  def hideText(self) :
    pj3d.removeFromParent("text")
  ####
  def hideText(self) :
    pj3d.removeFromParent("text")
  ####
  def showWin1(self) :
      tk.removeNodeHasPrefix("rect1")
      tk.removeNodeHasPrefix("lbl11")
      tk.removeNodeHasPrefix("lbl12")
      tk.removeNodeHasPrefix("lbl13")
      ####
      tk.createRectangle("rect1",
      600,100, 1.0,
      20,635-35,65534,
      0,0,0,self.alpha)##HideBehind;
      tk.createLabel("lbl11",
        1.0,
        20,750-35,65534,
        32, ##FontSize;
        255,255,255,255)
      tk.setLabelWidth("lbl11",600)
      tk.setText("lbl11","Hello, Label Text.")
      tk.createLabel("lbl12",
        1.0,
        20,750-50-35,65534,
        32, ##FontSize;
        255,255,255,255)
      tk.setLabelWidth("lbl12",600)
      tk.setText("lbl12","Hello, Label Text.")
      tk.createLabel("lbl13",
        1.0,
        20,750-100-35,65534,
        32, ##FontSize;
        255,255,255,255)
      tk.setLabelWidth("lbl13",600)
      tk.setText("lbl13","Hello, Label Text.")
      ####
      scrWidth = tk.getScrWidth()
      scrHeight = tk.getScrHeight()
      if scrWidth > scrHeight :
        tk.setPosition("rect1",20,565-2)
        tk.setPosition("lbl11",20,680-2)
        tk.setPosition("lbl12",20,680-2-50)
        tk.setPosition("lbl13",20,680-2-100)
  ####
  def hideWin1(self) :
      ##tk.removeFromCanvas("rect1")
      tk.removeNodeHasPrefix("rect1") ##YassunAdd;2026-0223;
      tk.removeNodeHasPrefix("lbl11")
      tk.removeNodeHasPrefix("lbl12")
      tk.removeNodeHasPrefix("lbl13")
  ####
  def sayWin1(self,what) :
    tk.setText("lbl1",what)
  ####
  def showCastTheDemonOutOf(self) :
    srcAbsPath=lse.bundleAppPath + \
"/PeterJohnImages/castTheDemonOutOf640x260.png"
    tk.createSprite("castTheDemonOutOf",
      srcAbsPath,
      640,260,1,
      200,200,65100) ##zPosition Big is in Front;
    tk.setPosition("castTheDemonOutOf",
      320,440) ##YassunAdd;2026-0223;
    ####
    scrWidth = tk.getScrWidth()
    scrHeight = tk.getScrHeight()
    if scrWidth > scrHeight :
      tk.setPosition("castTheDemonOutOf",370,390) ##YassunAdd;2026-0223;
    ####
    ####time.sleep(self.duration) ##YassunAdd;2026-0223;
    ##self.displayCountMax=10 ##YassunAdd;2026-0224;
    self.displayCountMAX=10 ##YassunAdd;2026-0224;
    self.displayCount=0
  ####
  def hideCastTheDemonOutOf(self) :
    ####tk.removeFromCanvas("castTheDemonOutOf")
    tk.removeNodeHasPrefix("castTheDemonOutOf") ##YassunAdd;2026-0223;
  ####
  def showBambooSpear(self) :
    srcAbsPath=lse.bundleAppPath + \
"/PeterJohnImages/bambooSpear640x340_BackgroundRemoved.png"
    tk.createSprite("bambooSpear",
      srcAbsPath,
      640,340,1,
      200,200,65000)
    tk.setPosition("bambooSpear",320,440) ##YassunAdd;2026-0223;
    ####
    scrWidth = tk.getScrWidth()
    scrHeight = tk.getScrHeight()
    if scrWidth > scrHeight :
      tk.setPosition("bambooSpear",370,390) ##YassunAdd;2026-0223;
    ####
    ####time.sleep(self.duration) ##YassunAdd;2026-0223;
    self.enemyDisplayCountMAX = 10 ##YassunAdd;2026-0224;
    self.enemyDisplayCount = 0
  ####
  def hideBambooSpear(self) :
    ####tk.removeFromCanvas("bambooSpear")
    tk.removeNodeHasPrefix("bambooSpear") ##YassunAdd;2026-0223;
  ####
  def initGame(self) :
    self.mateList = [##indexFromZero;
    "ApostlePeter-Image_0.jpg",
    "ApostleJohn-Image_0.jpg",
    "ImperialJapaneseArmy-Image_0.jpg",
    "ArkOfCovenant-Image_0.jpg",
    "EmperorHirohito-Image_0.jpg"
    ]
    self.daeList = [##indexFromZero;
    "apostle_Peter_2_5_hea_0824100245_texture.dae",
    "apostle_John_2_5_head_0824093543_texture.dae",
    "imperial_Japanese_arm_0824095124_texture.dae",
    "ark_of_covenant_0825123932_texture.dae",
    "emperor_Hirohito_2_5__0824094315_texture.dae"
    ]
    self.create3dModel(self.mateList[0],self.daeList[0],
    "Mesh_0","fox")
    pj3d.setPosition("fox",5.0,0.5,34)
    ####create3dModel(self.mateList[1],self.daeList[1],
    ####  "Mesh_0","john")
    ####
    self.bgmList = [##indexFromZero;
    "maou_bgm_fantasy06(Opening)(FieldMovementBefore).mp3",
    "maou_bgm_fantasy08(Seeking)(FiledMovementAfter).mp3",
    "maou_bgm_fantasy09(Horror).mp3",
    "maou_bgm_fantasy10(EternalPeace).mp3",
    "maou_bgm_fantasy12(Battle).mp3",
    "maou_game_event38(Zenmetsu).mp3"
    ]
    self.seList = [##indexFromZero;
    "maou_se_8bit07(SomethingGet)(Pin).wav",
    "maou_se_8bit14(SomethingGet)(KyuKyuKyuKyu).wav",
    "maou_se_8bit17(MonsterAppearedShort).wav",
    "maou_se_8bit22(Zuba).wav",
    "maou_se_8bit24(MonsterAppearedLong).wav",
    "maou_se_onepoint24(CorrectAnswer).wav",
    "maou_se_onepoint33(BadAnswer).wav"
    ]
    ####
    self.speed = 0.1
    self.cameraRotAngle = 0
    self.blenderAdjust = 90
    self.cameraDistMax = 2.2
    self.cameraDistMin = 1.9
    self.diffBase = 0.2 ##To Avoid Passing Through;
    self.cameraYmax = 1.9
    self.cameraYmin = 0.25
    self.cameraYdiff = 0.04
    self.angleBase = 5 ##Each Five Degrees;;
    self.diffAngle = 0
    self.beforeFx = 0
    self.beforeFz = 0
    self.contactDx = 0
    self.contactDz = 0
    self.eventX = -1
    self.eventY = -1
    self.evRightX = -1
    self.evRightY = -1
    self.eventNum = -1 ##YassunAdd;2026-0226;
    ####
    self.foxLevelL = 0
    self.foxXP = 0
    self.foxAttackK = 0
    self.sumOfFoxAttackK = 0
    self.foxMaxHP = 10
    self.hitPointH = 10
    ####
    self.monsterLevelN = 0
    self.monsterKindM = 0
    self.monsterAttackJ = 0
    ####
    self.enemyName = "" ##1stStep
    self.existEnemy = 0 ##2ndStep
    ####
    self.battleTurnINIT = 0
    self.battleTurnFOX = 1
    self.battleTurnENEMY = 2
    self.battleTurnReplay = 3
    self.battleTurnConvSTOPfromFOX = 4
    self.battleTurnConvSTOPfromENEMY = 5
    self.battleTurnLastWordContinue = 6
    self.battleTurnLastWordContinue2 = 7
    self.battleTurnLastWordEnd = 8
    self.battleTurnEpilogContinue = 9
    self.battleTurnEpilogContinue2 = 10
    self.battleTurnEpilogEnd = 11
    self.battleTurnEND = 12
    ####
    self.battleTurn = self.battleTurnINIT
    ####
    self.win3TurnINIT = 0
    self.win3TurnAskTouch3Continue = 1
    self.win3TurnAskTouch3Continue2 = 2
    self.win3TurnAskTouch3Continue3 = 3
    self.win3TurnAskTouch3Continue4 = 4
    self.win3TurnAskTouch3End = 5
    self.win3TurnEpilogContinue = 6
    self.win3TurnEpilogStartOver = 7
    self.win3Turn = self.win3TurnINIT
    self.playBGM(self.bgmList[0])##Opening;
    ###
    self.alpha=80 ##RGBAlpha;YassunAdd;2026-0221;
    ##self.showWin3()
    ##self.sayWin3AskTouch3Continue(f"ApostlePeter Got a Commandment from Jesus Christ in order to preach the Gospel and save all the people from the Sins to worship Evil idol.")
    ####
    self.d = (90/180) * math.pi
    self.rotateCameraAroundFox( self.cameraRotAngle )
    ####
    pj3d.removeNodeHasPrefix("sideWall") ##YassunAdd;2026-0220;
    self.createMaze()
    self.threeDimMap = self.maze_base
    fx,fy,fz = pj3d.getPosition("fox")
    fz,fx=self.getFZFXfromZX(self.sz,self.sx)
    pj3d.setPosition("fox",fx,fy,fz) ##YassunAdd;2026-0223;
    pj3d.setPosition("camera",fx,0.77,fz+2.2) ##YassunAdd;2026-0223;
    self.showWin1() ##YassunAdd;2026-0223;
    self.enemyFullName = "" ##YassunAdd;2026-0223;
    self.updateWin1() ##YassunAdd;2026-0223;
    ####
    self.boxCenterHeight=-1.0
    for i in range(0,len(self.threeDimMap) ) :
      for j in range(0,len(self.threeDimMap[0]) ) :
        if self.threeDimMap[i][j] == "#" :
          self.putSideWall(j,i)
    ####
    self.AMACEstr="All Men Are Created Equal"
    self.showText(\
      self.AMACEstr,\
      self.sx,self.sz) ##YassunAdd;2026-0221;
    ####
    ####self.duration=0.2 ##Unit Seconds;##YassunAdd;2026-0223;
    ###self.showCastTheDemonOutOf() ##for PositionAdjusting;
    self.displayCountMAX = 0
    self.displayCount = 0
    self.enemyDisplayCountMAX = 0
    self.enemyDisplayCount = 0
####
  def createMaze(self) :
    sys.setrecursionlimit(10**6) ##YassunAdd;2026-0217;
    ##self.height = 13
    ##self.width = 13
    ##self.height = 9
    ##self.width = 9
    self.height = 7
    self.width = 7
    self.maze_base = [["#"]*self.width for _ in range(self.height)]
    self.maze_base[self.height-2][1] = " " ##startingPoint;
    self.dx = [(1,2), (-1,-2), (0,0), (0,0)] ##X-Axis Vector;
    self.dy = [(0,0), (0,0), (1,2), (-1,-2)] ##Y-Axis Vector;
    ####
    self.sz = self.height - 2
    self.sx = 1
    self.makeMaze(self.sz, self.sx)
    self.maze_base[self.sz][self.sx] = "S" ##Start;
    ##maxDist = -1
    ##while maxDist < 10 : ##YassunAdd;2026-0226;
    maxDist, self.gz,self.gx = self.findMaxShortestPath(self.sz,self.sx)
    ####
    self.maze_base[self.gz][self.gx] = "G" ##Goal;
    ####self.printMaze()
    ####
    ##self.arkX = 2 ##Left;;
    ##self.arkZ = 7 ##Top;;
    ##self.arkX = 1 ##Left;;
    ##self.arkZ = 1 ##Top;;
    ####
    ####self.arkX = 4 ##Left;;
    ####self.arkZ = 11 ##Top;;
    self.arkX = self.gx ##Left;;
    self.arkZ = self.gz ##Top;;
    self.putArkAt(self.arkX, self.arkZ)
    pj3d.eulerAngles("ark",0,2*self.d,0) ##Line315;
    ####self.empX = 1 ##Left;;
    ####self.empZ = 10 ##Bottom;;
    self.empX = self.sx ##Left;;
    self.empZ = self.sz ##Bottom;;
    ##
    tk.title("Touch [3] to see the Map.") ##YassunAdd;2026-0228;
  ####
  def makeMaze(self, ny, nx) : ##YassunAdd;2026-0217;
    array = list(range(4)) 
    random.shuffle(array) ##Determine the going Direction Randomly;
    for i in array:
      if ny+self.dy[i][1]<1 or \
        ny+ self.dy[i][1]>=self.height: ##if it is Over the surrounding Wall, Pass Through;
        continue
      if nx+ self.dx[i][1]<1 or \
        nx+ self.dx[i][1]>=self.width: ##if it is Over the surrounding Wall, Pass Through;
        continue
      if self.maze_base[ny+ self.dy[i][1]][nx+ self.dx[i][1]]==" ": ## if the Twh Ahead Block has already Opened, PassThrough;
        continue
      for j in range(2): ##Dig the New Way;
        self.maze_base[ny+self.dy[i][j]][nx+self.dx[i][j]] = " "
      self.makeMaze(ny+self.dy[i][1], nx+self.dx[i][1]) ##Move to the Digged Block;
    ####
  ####
  def findMaxShortestPath(self, sy, sx) : ####, maze, start):
    maze = self.maze_base
    start = (sy,sx)
    ####start = (self.sy, self.sx)
    ####
    rows, cols = len(maze), len(maze[0])
    # Array which Retains the Distnace ( NotVisited; -1 )
    distances = [[-1] * cols for _ in range(rows)]
    # initialized Starting Point;
    ####sy, sx = start
    distances[sy][sx] = 0
    queue = deque([(sy, sx)])
    maxDist = 0
    farthest_node = start
    # Right,Left,Down,Up; Moving Vector;
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    ####
    while queue :
      y, x = queue.popleft()
      # Update if the currenct Distance is Max;
      if distances[y][x] > maxDist :
        maxDist = distances[y][x]
        farthest_node = (y, x)
        gy = y
        gx = x
      for dy, dx in directions :
        ny, nx = y + dy, x + dx ##NewY,NewX;
        # in the Maze and it is the way( " " ) and NotVisited( -1) ;;
        if 0 <= ny < rows and 0 <= nx < cols and           maze[ny][nx] == " " and distances[ny][nx] == -1 :
          distances[ny][nx] = distances[y][x] + 1
          queue.append((ny, nx)) ##AppendQueueOnlyWhenNotVisited;
    ####
    ####return max_dist, farthest_node
    return maxDist, gy,gx ##returnGoal;
  ####
  def printMaze(self) :
    ##for i in self.maze_base :##
    for i in range(0,len(self.maze_base) ) :
      s = ""
      for j in range(0,len(self.maze_base[0]) ) :
        s += self.maze_base[i][j]
      ##lse.print(f"s;{s}")
      tk.setTitleLabelFontColor(0,0,255,255) ##Blue;YassunAdd;2026-0404;
      lse.print(f"{s}") ##YassunAdd;2026-0228;
  ####
  def putSideWall(self,x,z) :
    srcAbsPath=lse.bundleAppPath + \
"/PeterJohnImages/stoneWall_00120.jpg"
    pj3d.createBox(f"sideWall-z{z:02}-x{x:02}",
      3,3,3,0.0, ## Height(2);
      x * 3 + 1.5, self.boxCenterHeight, z * 3 + 1.5,
      0,0,255,255) ##Blue;Alpha255;
    pj3d.setMaterial(f"sideWall-z{z:02}-x{x:02}",srcAbsPath)
    ###pj3d.setPhysicsBodyStatic(f"sideWall-z{z:02}-x{x:02}",
    ###  4,1,0)##Static(catergory,contactTest,collision);sideWall;Colides;Fox;
    pj3d.setPhysicsBodyStatic(f"sideWall-z{z:02}-x{x:02}",
      4,2,0)##Static(catergory,contactTest,collision);sideWall;Colides;Sphere;
  ####
  def dist(self, fx, fy, fz, cx, cy, cz ) :
    dist = math.sqrt(math.pow(fx - cx,2)+math.pow(fy-cy,2)+math.pow(fz-cz,2))
    if dist < 0.001 :
      dist = 0.001
    return dist
  ####
  def rotateAaroundB(self, nameA, nameB, angle) :
    angle = angle + self.blenderAdjust
    fx,fy,fz = pj3d.getPosition(nameB)
    cx,cy,cz = pj3d.getPosition(nameA)
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    if dist > self.cameraDistMax :
      dist = self.cameraDistMax
    if dist < self.cameraDistMin :
      dist = self.cameraDistMin
    dx = dist * math.cos((math.pi/180)*angle)
    if dx >= self.cameraDistMax :
      dx = self.cameraDistMax
    dz = dist * math.sin((math.pi/180)*angle)
    if dz >= self.cameraDistMax :
      dz = self.cameraDistMax
    cx = fx + dx
    cz = fz + dz
    pj3d.setPosition(nameA,cx, cy, cz ) ##Line85;;
  ####
  def rotateCameraAroundFox(self, angle) :
    self.rotateAaroundB("camera","fox",angle)
  ####
  def showPos(self) :
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    z,x = self.getZXfromModel("fox")
    pj3d.setPosition("omniLight",cx,4,cz)##MakeGreenFloor;
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    ####
    if self.win3Turn != self.win3TurnINIT :
      tk.title("")
      tk.updateMainLabel("")
      return
    if self.battleTurn != self.battleTurnINIT :
      tk.title("")
      tk.updateMainLabel("")
      return
    ####
    ##tk.title(f"(fx,fy,fz);({fx:.2f},{fy:.2f},{fz:.2f})\n")
    ##tk.appendTitleLabel(
    ##  f"(x,z);({x:2d},{z:2d})\n")
    ##tk.appendTitleLabel(f"(cx,cy,cz);({cx:.2f},{cy:.2f},{cz:.2f})\n")
    ##tk.appendTitleLabel(f"cameraRotAngle;{self.cameraRotAngle},dist;{dist:.2f}")
    ##tk.updateMainLabel(f"(fx,fy,fz);({fx:.2f},{fy:.2f},{fz:.2f})\n" +
    ## f"(x,z);({x:2d},{z:2d})\n" +
    ## f"(cx,cy,cz);({cx:.2f},{cy:.2f},{cz:.2f})\n" +
    ## f"cameraRotAngle;{self.cameraRotAngle},dist;{dist:.2f}")
    tk.updateMainLabel(
     f"(x,z);({x:2d},{z:2d})\n" +
     f"cAngle;{self.cameraRotAngle}")
  ####
  def keyPress(self, eventKeySym):
    ####tk.updateMainLabel("eventKeySym:" + eventKeySym)
    if eventKeySym == "Up" :##ResetGame;;
      self.resetGame()
      return
    elif eventKeySym == "ControlP" : ##forTestUse;
      pj3d.changePortRaitGamePadToHistoricMode()
      return
    elif eventKeySym == "ControlN" : ##forTestUse;
      pj3d.changePortRaitGamePadToThreeDimMode()
      return
  ####
  def contact(self, contactNodeA, contactNodeB, contactNormalX, contactNormalY, contactNormalZ ):
    if str(contactNodeA) == "fox" or str(contactNodeB) == "fox" :
      self.eventX = -1 ##To Stop Motion;;
      self.eventY = -1 ##To Stop Motion;;
      fx,fy,fz = pj3d.getPosition("fox")
      ##
      diffFx = fx - self.beforeFx
      diffFz = fz - self.beforeFz
      ####
      if diffFx >= 0 :
        dx =  -math.fabs( contactNormalX )
      else :
        dx = math.fabs( contactNormalX )
      ####fy = fy + contactNormalY
      if diffFz >= 0 :
        dz = -math.fabs( contactNormalZ )
      else :
        dz = math.fabs( contactNormalZ )
      ####tk.updateMainLabel(f"nodeA;{str(contactNodeA)}, nodeB;{str(contactNodeB)}, normal;({contactNormalX:.2f},{contactNormalY:.2f},{contactNormalZ:.2f})")
      self.moveFoxContact(fx,fy,fz,dx,dz)
  ####
  def moveFoxContact(self, fx,fy,fz,dx,dz) :
    self.contactDx = dx
    self.contactDz = dz
  ####
  def motion(self, eventX, eventY):
    ####if eventX != -1 and eventY != -1 :
    ####  tk.updateMainLabel("(eventX,eventY):("+ str(eventX) + "," + str(eventY) + ")" )
    self.eventX = eventX
    self.eventY = eventY
  ####
  def motionRight(self, evRightX, evRightY):
    ####if evRightX != -1 and evRightY != -1 :
    ####  tk.updateMainLabel("(evRightX,evRightY):("+ str(evRightX) + "," + str(evRightY) + ")" )
    self.evRightX = evRightX
    self.evRightY = evRightY
  ####
  def turnFront(self) :
    y = 0 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Front
  ##
  def turnRight(self) :
    y = 1 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Right
  ##
  def turnRear(self) :
    y = 2 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Rear
  ##
  def turnLeft(self) :
    y = 3 - self.cameraRotAngle/90
    pj3d.eulerAngles("fox",0*self.d,y*self.d,0) ##Left
  ####
  def motionFromGameLoop(self) :
    if self.eventX == -1 and self.eventY == -1 :
      return
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    ####m1 = (fz-cz)/(fx-cx)
    ####m2 = -(fx-cx)/(fz-cz)
    dx = 0
    dy = 0
    if self.eventX  >= 320 + 64 : ##Right
      self.turnRight()
      dx =  - (fz-cz)/dist
      dz = (fx-cx)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    elif self.eventX < 320 - 64 : ##Left
      self.turnLeft()
      dx =  (fz-cz)/dist
      dz =  - (fx-cx)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    ####
    if self.eventY >= 240 + 48 :##Rear
      self.turnRear()
      dx =  (fx-cx)/dist
      dz = (fz-cz)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    elif self.eventY < 240 - 48 :##Front
      self.turnFront()
      dx = - (fx-cx)/dist
      dz = - (fz-cz)/dist
      self.moveFox(fx,fy,fz,dx,dz)
    ####
    self.rotateCameraAroundFox( self.cameraRotAngle )
  ####
  def motionRightFromGameLoop(self) :
    if self.evRightX == -1 and self.evRightY == -1 :
      return
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    cx,cy,cz = pj3d.getPosition("camera")
    dist = self.dist(fx,fy,fz,cx,cy,cz)
    dx = 0
    dy = 0
    if self.evRightY >= 240 + 48 :##Rear
      cy = cy + self.cameraYdiff
      if cy >= self.cameraYmin and cy <= self.cameraYmax :
        pj3d.setPosition("camera",cx, cy, cz)
        return
    elif self.evRightY < 240 - 48 :##Front
      cy = cy - self.cameraYdiff
      if cy >= self.cameraYmin and cy <= self.cameraYmax :
        pj3d.setPosition("camera",cx, cy, cz)
        return
    ####
    if self.evRightX  >= 320 + 64 : ##Right;BackGround Goes Left;
      self.diffAngle = self.angleBase
    elif self.evRightX  < 320 - 64 : ##Left;BackGround Goes Right;
      self.diffAngle = -self.angleBase
  ####
  def motionCanvas(self, evCanvasX, evCanvasY):
    pass ##YassunAdd;2025-0914;
    ####if evCanvasX != -1 and evCanvasY != -1 :
    ####  tk.updateMainLabel("(evCanvasX,evCanvasY):(" + str(evCanvasX) + "," + str(evCanvasY) + ")" )
  ####
  def moveFox(self, fx,fy,fz,dx,dz) :
    self.beforeFx = fx
    self.beforeFz = fz
    fx = fx + dx * self.diffBase
    fz = fz + dz * self.diffBase
    ####
    z,x = self.getZXfromFZFX(fz,fx)
    ##if self.threeDimMap[z][x] == 1 :
    if self.threeDimMap[z][x] == "#" : ##YassunAdd;2026-0221;
      return
    ####
    pj3d.setPosition("fox", fx, fy, fz)
    ####
    self.turnEulerAngles("text")
    ####
    ####lse.print(f"moveFox();win3Turn;{self.win3Turn},battleTurn;{self.battleTurn},monsterBaseN;{self.monsterLevelN},existEnemy;{self.existEnemy}")
    if self.monsterLevelN == 0 and x == self.arkX and z == self.arkZ :
      pj3d.removeFromParent( "ark" )
      self.monsterLevelN = 2
      self.foxLevelL = self.foxLevelL + 1
      self.updateWin1() ##YassunAdd;2026-0228;
      ####showWin2()
      self.stopBGM()
      self.playSE(self.seList[0])##SomethingGet;
      self.playBGM(self.bgmList[1])##FieldMovementAfter;
      ####self.showWin3()
      ####self.sayWin3AskTouch3End(f"You Got 'CovenantBox'!!")
      self.win3Turn = self.win3TurnAskTouch3End ##Line752;
      self.foxMaxHP = 15
      if self.hitPointH < 15 :
        self.hitPointH = 15
      return
    if self.monsterLevelN == 2 and x == self.empX and z == self.empZ :
      self.monsterLevelN = 4
    if self.existEnemy == 1 :##AvoidAppearingMultipleEnemy;
      return
    ####
    import random ##Line557;
    if self.monsterLevelN < 2 and random.randint(1,200) == 1 :
      self.setEnemyName()
    elif self.monsterLevelN == 2 and random.randint(1,150) == 1 :
      self.setEnemyName()
    elif self.monsterLevelN == 4 and random.randint(1,10) == 1 :
      self.setEnemyName()
  ####
  def updateWin1(self) :
    ##fString Can Specify String Length as {fullName:length}.
    if self.enemyFullName == "" :
      ####self.sayWin1(f"PeterLincoln;HP;{self.hitPointH:3d},LV;{self.foxLevelL},XP;{self.foxXP}\n")
      peterName = "PeterLincoln"
      tk.setText("lbl12","") ##YassunAdd;2026-0223;
      tk.setText("lbl13","") ##YassunAdd;2026-0228;
      tk.setText("lbl11",f"{peterName:<20};HP;{self.hitPointH:3d},LV;{self.foxLevelL},XP;{self.foxXP}\n")
      if self.hitPointH < 10 :
        tk.setLabelFontColor("lbl11",255,0,0,255)
    else :
      ####self.sayWin1(f"PeterLincoln;HP;{self.hitPointH:2d},LV;{self.foxLevelL},XP;{self.foxXP}\n{self.enemyFullName};HP;{self.enemyHitPoint:2d},LV;{self.monsterLevelN}")
      peterName = "PeterLincoln"
      tk.setText("lbl11",f"{peterName:<20};HP;{self.hitPointH:2d},LV;{self.foxLevelL},XP;{self.foxXP}")
      if self.hitPointH < 10 :
        tk.setLabelFontColor("lbl11",255,0,0,255)
      tk.setText("lbl12",f"{self.enemyFullName};HP;{self.enemyHitPoint:2d},LV;{self.monsterLevelN}")
      if self.enemyHitPoint < 10 :
        tk.setLabelFontColor("lbl12",255,0,0,255)
  ####
  def setEnemyName(self) :
    if self.enemyName != "" :##AlreadySet;;
      return
    ##
    if self.monsterLevelN < 2 :
      self.monsterKindM = random.randint(0,3) + self.monsterLevelN + 1 ##3,4,5,6;;
    elif self.monsterLevelN == 2 :
      self.monsterKindM = random.randint(0,2) + self.monsterLevelN + 2 ##6,7,8;Adjust1;
    elif self.monsterLevelN == 4 :
      self.monsterKindM = random.randint(0,1) + self.monsterLevelN + 3 ##7,8;Adjust2;
    ####self.enemyHitPoint = self.monsterLevelN * 5 ##5,10,15;;
    if self.monsterLevelN < 2 :
          self.enemyHitPoint = 5
    elif self.monsterLevelN == 2 :
          self.enemyHitPoint = 10
    elif self.monsterLevelN == 4 :
          self.enemyHitPoint = 15
    if self.monsterKindM >=1 and self.monsterKindM <= 7 :
      self.enemyName = "army"
      self.enemyFullName = "ImperialJaBaalArmy"
    elif self.monsterKindM == 8 :
      self.enemyName = "emperor"
      self.enemyFullName = "EvilJaBaalEmperor"
    ##
    self.setExistEnemy()
  ####
  def getAngle(self) :
    if self.cameraRotAngle >= 315 or self.cameraRotAngle < 45 :##OR;CameraSeesRear
      angle = 0 ##EnemySeesFront
    elif self.cameraRotAngle >= 45 and self.cameraRotAngle <  135 :##CameraSeesRight
      angle = -1 ##EnemySeesLeft
    elif self.cameraRotAngle >= 135 and self.cameraRotAngle <= 225 :##CameraSeesFront
      angle = 2 ##EnemySeesRear
    elif self.cameraRotAngle >= 225 and self.cameraRotAngle < 315 :##CameraSeesLeft
      angle = 1 ##EnemySeesRight
    return angle
  ####
  def turnEulerAngles(self,modelName) :
    angle = self.getAngle()
    pj3d.eulerAngles(modelName,
        0,self.d*angle,0)
  ####
  def setExistEnemy(self) :
    ####lse.print(f"existEnemy;{self.existEnemy}")
    ####self.sayWin2fromFOX(f"existEnemy;{self.existEnemy}")
    if self.enemyName == "" :
      return
    if self.existEnemy == 1 :
      return
    ##
    z,x = self.getZXfromModel("fox")
    if self.cameraRotAngle >= 315 or self.cameraRotAngle < 45 :##OR;CameraSeesRear
      enemyX = x
      enemyZ = z - 1
    elif self.cameraRotAngle >= 45 and self.cameraRotAngle <  135 :##CameraSeesRight
      enemyX = x + 1
      enemyZ = z
    elif self.cameraRotAngle >= 135 and self.cameraRotAngle <= 225 :##CameraSeesFront
      enemyX = x
      enemyZ = z + 1
    elif self.cameraRotAngle >= 225 and self.cameraRotAngle < 315 :##CameraSeesLeft
      enemyX = x - 1
      enemyZ = z
    self.enemyAngle = self.getAngle()
    ##
    ##sayWin2(f"enemyZ;{enemyZ},enemyX;{enemyX}")
    if self.win3Turn != self.win3TurnINIT :
      self.enemyName = "" ##resetEnemyName;;
      return
    ##
    if enemyZ == self.arkZ and enemyX == self.arkX :
      self.enemyName = "" ##resetEnemyName;;
      return
    ####
    ####lse.print(f"enemyZ;{enemyZ},enemyX;{enemyX}")
    ####if self.threeDimMap[enemyZ][enemyX] == 0 :
    if self.threeDimMap[enemyZ][enemyX] == " " : ##YassunAdd;2026-0221;
      self.putEnemyAt(self.enemyName,enemyX,enemyZ)
      self.turnEulerAngles(self.enemyName)
      self.existEnemy = 1
      self.showWin1()
      self.updateWin1()
      ####self.showWin2() ##YassunCommentOut;2026-0223;
      self.stopBGM()
      self.playSE(self.seList[4])##Appeared!!
      if self.enemyName == "army" :
        self.playBGM(self.bgmList[4])##Battle
        tk.setText("lbl13",f"({self.enemyFullName}); Nation People have Never Wanted any War.") ##YassunAdd;2026-0228;
      elif self.enemyName == "emperor" :
        self.playBGM(self.bgmList[2])##Horror
        tk.setText("lbl13",f"({self.enemyFullName}); I Want Money from War-Businesses.") ##YassunAdd;2026-0228;
      ####
      self.eventNum = -1 ##YassunAdd;2026-0221;
      ####self.sayWin2fromFOX(f"{self.enemyFullName} Appeared!!")
      self.battleTurn = self.battleTurnConvSTOPfromFOX
      return
    else :
      self.enemyName = "" ##resetEnemyName;;
  ####
  def resetGame(self) :
    if self.enemyName == "army" :
      pj3d.removeFromParent("army")
    elif self.enemyName == "emperor" :
      pj3d.removeFromParent("emperor")
    if self.enemyName != "" :
      ####self.hideWin1()
      ####self.hideWin2()##YassunCommentOut;2026-0223;
      pass
    ##if self.win3Turn != self.win3TurnINIT :
    ##  self.hideWin3()
    tk.removeAllFromCanvas()
    ####
    self.initGame()
  ####
  def button(self, eventNum):
    self.eventNum = eventNum ##YassunAdd;2026-0221;
  ####
  def procEventNum(self) : ##YassunAdd;2026-0221;
    ####tk.updateMainLabel("eventNum:" + str(eventNum))
    ####
    if self.eventNum == 3 :
      ####tk.setTitleLabelFontColor(0,0,255,0) ##Blue;
      tk.setLabelFontColor("titleLabel",0,0,255,255) ##Blue;
      tk.title("")
      self.printMaze() 
      self.eventNum = -1 ##YassunAdd;2026-0228;
    ####
    if self.win3Turn == self.win3TurnAskTouch3Continue :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        ####self.sayWin3AskTouch3Continue2(
        self.win3Turn = self.win3TurnAskTouch3Continue2
        return
    ####
    if self.win3Turn == self.win3TurnAskTouch3Continue2 :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        ####self.sayWin3AskTouch3Continue3(
        self.win3Turn = self.win3TurnAskTouch3Continue3
        return
    ##
    if self.win3Turn == self.win3TurnAskTouch3Continue3 :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        ####self.sayWin3AskTouch3Continue4(
        self.win3Turn = self.win3TurnAskTouch3Continue4
        return
    ##
    if self.win3Turn == self.win3TurnAskTouch3Continue4 :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        ####self.sayWin3AskTouch3End(
        self.win3Turn = self.win3TurnAskTouch3End
        return
    ####
    if self.win3Turn == self.win3TurnAskTouch3End :
      ##if eventNum == 3 :##
      if 1==1 : ##YassunAdd;2026-0221;
        ####self.hideWin3()
        ##self.showText()
        self.showText("All Men Are Created Equal",self.sx,self.sz) ##YassunAdd;2026-0221;
        self.win3Turn = self.win3TurnINIT
        return
    ####
    elif self.win3Turn == self.win3TurnEpilogContinue :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        ##self.sayWin3TurnEpilogStartOver( ##Peter Died
        tk.setText("lbl12","Heavenly Father will Judge the Corrupted Human Authority.\n[GAME OVER] Touch [4] to StartOver.")
        self.win3Turn = self.win3TurnEpilogStartOver ##YassunAdd;2026-0228;ThisNeedsAfterPlayBGM(EternalPeace);;
        self.battleTurn = self.battleTurnReplay ##YassunAdd;2026-0227;;ThisNeedsAvoidFlashingRedMessage;
        return
    ####
    if self.win3Turn == self.win3TurnEpilogStartOver :
      if self.eventNum == 4 :##StartOver;
        ####self.hideWin3()
        self.resetGame()
        return
    ####
    if self.battleTurn == self.battleTurnReplay :
      if self.eventNum == 4 :##StartOver;;
        self.resetGame()
        return
    elif self.battleTurn == self.battleTurnEND :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        pj3d.removeFromParent( self.enemyName )
        self.enemyName = "" ##1stStep
        self.enemyFullName = "" ##1stStep
        self.existEnemy = 0 ##2ndStep
        self.updateWin1()
        ####self.hideWin1()
        ####self.hideWin2()  ##YassunCommentOut;2026-0223;
        ##self.showText()
        self.showText("All Men Are Created Equal",self.sx,self.sz) ##YassunAdd;2026-0221;
        self.stopBGM()
        if self.monsterLevelN < 2 :
          self.playBGM(self.bgmList[0])##Opening;FieldMovementBefore;
        else :
          self.playBGM(self.bgmList[1])##FieldMovementAfter;
        self.battleTurn = self.battleTurnINIT
        return
    ####
    elif self.battleTurn == self.battleTurnConvSTOPfromFOX :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        if self.enemyHitPoint > 0 :##BattleContinue;
          self.battleTurn = self.battleTurnENEMY
          return
        elif self.enemyHitPoint <= 0 : ##PeterWon;
          self.hitPointH = self.foxMaxHP
          self.foxXP = self.foxXP + self.sumOfFoxAttackK
          self.levelUpXP = 20 + self.foxLevelL * 5
          if self.foxXP >= self.levelUpXP :
            self.foxLevelL = self.foxLevelL + 1
            self.foxXP = self.foxXP - self.levelUpXP
            if self.enemyName == "army" :
              ####self.sayWin2LastWordContinue(
              self.battleTurn = self.battleTurnLastWordContinue
              self.sumOfFoxAttackK = 0
              return
            elif self.enemyName == "emperor" :
              ####self.sayWin2LastWordContinue(
              self.battleTurn = self.battleTurnLastWordContinue
              self.sumOfFoxAttackK = 0
              return
          else :
            if self.enemyName == "army" :
              ####self.sayWin2LastWordContinue(
              self.battleTurn = self.battleTurnLastWordContinue
              self.sumOfFoxAttackK = 0
              return
            elif self.enemyName == "emperor" :
              ####self.sayWin2LastWordContinue(
              self.battleTurn = self.battleTurnLastWordContinue
              self.sumOfFoxAttackK = 0
              return
          ####
    elif self.battleTurn == self.battleTurnLastWordContinue :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        if self.enemyName == "army" :
          self.stopBGM()
          self.playBGM(self.bgmList[3])##EternalPeace;
          ####self.sayWin2LastWordContinue2(
          self.battleTurn = self.battleTurnLastWordContinue2
          return
        elif self.enemyName == "emperor" :
          ####self.sayWin2EpilogContinue(
          self.battleTurn = self.battleTurnEpilogContinue
          return
    elif self.battleTurn == self.battleTurnLastWordContinue2 :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        if self.enemyName == "army" :
          ####self.sayWin2LastWordEnd(
          self.battleTurn = self.battleTurnEND
          return
    elif self.battleTurn == self.battleTurnEpilogContinue :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        pj3d.removeFromParent( self.enemyName )
        self.enemyName = "" ##1stStep
        self.enemyFullName = "" ##1stStep
        self.existEnemy = 0 ##2ndStep
        self.updateWin1()
        ####self.hideWin1()
        ####self.hideWin2() ##YassunCommentOut;2026-0223;
        ##self.showText()
        self.showText("All Men Are Created Equal",self.sx,self.sz) ##YassunAdd;2026-0221;
        self.battleTurn == self.battleTurnEND
        self.stopBGM()
        self.playBGM(self.bgmList[3])##EternalPeace;
        ####self.showWin3() ####SHOW WINDOW THREE;;
        ####self.sayWin3TurnEpilogContinue(
        self.win3Turn = self.win3TurnEpilogContinue
        return
      ####
    elif self.battleTurn == self.battleTurnEpilogEnd :
      if self.eventNum == 4 :
        ####self.hideWin3()
        self.battleTurn = self.battleTurnINIT
        self.resetGame()
        return
    ####
    elif self.battleTurn == self.battleTurnConvSTOPfromENEMY :
      ##if eventNum == 3 :
      if 1==1 : ##YassunAdd;2026-0221;
        if self.hitPointH >= 0 :##battleContinue
          ####self.sayWin2FoxTurn(f"Peter's Turn")
          self.battleTurn = self.battleTurnFOX
          return
        elif self.hitPointH < 0 :
          self.stopBGM()
          self.playBGM(self.bgmList[5])##Zenmetsu
          ####self.sayWin2BattleReplay(f"Peter Died.")
          self.battleTurn = self.battleTurnReplay
          return
    ####
    elif self.battleTurn == self.battleTurnFOX :
      if self.eventNum == 1 :
        if self.displayCount < self.displayCountMAX : ##YassunAdd;2026-0224;
          return
        self.hideBambooSpear() ##YassunAdd;2026-0223;
        self.showCastTheDemonOutOf() ##YassunAdd;2026-0221;
        self.monsterAttackJ = random.randint(0, self.monsterKindM - 1 )
        self.foxAttackK = random.randint(0, 3) + self.foxLevelL
        if self.monsterAttackJ <= self.foxAttackK :
          self.enemyHitPoint = self.enemyHitPoint - self.foxAttackK
          self.sumOfFoxAttackK = self.sumOfFoxAttackK + self.foxAttackK
          self.updateWin1()
          self.playSE(self.seList[5])##CorrectAnswer
          self.eventNum = -1 ##YassunAdd;2026-0221;
          if self.enemyName == "army" :
            ####self.sayWin2fromFOX(
            self.battleTurn = self.battleTurnConvSTOPfromFOX
            return
          if self.enemyName == "emperor" :
            ####self.sayWin2fromFOX(
            self.battleTurn = self.battleTurnConvSTOPfromFOX
            return
  ####
  def gameLoop(self) :
    self.motionFromGameLoop()
    self.motionRightFromGameLoop()
    ####
    self.procEventNum() ##YassunAdd;2026-0221;
    ####
    if self.diffAngle != 0 :
      self.cameraRotAngle = ( self.cameraRotAngle + self.diffAngle ) % 360 ## -90 = (-1)*360 + 270; (-90 % 360)->270, Needs to be Plus Number;
      self.rotateCameraAroundFox( self.cameraRotAngle )
      self.diffAngle = 0
    ####
    fx,fy,fz = pj3d.getPosition("fox")
    if self.contactDx != 0 :
      fx += self.contactDx
      self.contactDx = 0
    if self.contactDz != 0 :
      fz += self.contactDz
      self.contactDz = 0
    ####
    z,x = self.getZXfromFZFX(fz,fx)
    ####if self.threeDimMap[z][x] == 0 :
    if z<=self.height and x<=self.width and self.threeDimMap[z][x] == " " : ##YassunAdd;2026-0223;
      pj3d.setPosition("fox",fx,fy,fz)
    self.showPos()
    ####
    if self.displayCount < self.displayCountMAX : ##YassunAdd;2026-0224;
      self.displayCount += 1
      return
    self.hideCastTheDemonOutOf()
    if self.enemyDisplayCount < self.enemyDisplayCountMAX : ##YassunAdd;2026-0224;
      self.enemyDisplayCount += 1
      return
    self.hideBambooSpear()
    ####
    if self.enemyName == "" :##NeedThisToAvoidBug;
      return
    if self.existEnemy == 0 :
      return
    ####
    if self.hitPointH < 0 : ##YassunAdd;2026-0223;
      tk.setText("lbl12","Peter Died. Touch [4] to StartOver.") ##YassunAdd;2026-0223;
      self.hideCastTheDemonOutOf()
      self.hideBambooSpear()
      return
    if self.enemyHitPoint <= 0 : ##YassunAdd;2026-0223;
      self.hideCastTheDemonOutOf()
      self.hideBambooSpear()
      return 
    ##
    ##if random.random() >= 0.9 :
    if random.random() >= 0.95 : ##YassunAdd;2026-0224;
      self.battleTurn = self.battleTurnENEMY ##YassunAdd;2026-0221;
    if self.battleTurn != self.battleTurnENEMY :
      return
    self.enemyBattleTurn()
  ####
  def enemyBattleTurn(self) :
    if self.battleTurn == self.battleTurnENEMY :
      if self.enemyDisplayCount < self.enemyDisplayCountMAX : ##YassunAdd;2026-0224;
        return
      ####self.hideCastTheDemonOutOf() ## ##YassunAdd;2026-0223;
      self.showBambooSpear() ##YassunAdd;2026-0221;
      self.monsterAttackJ = random.randint(0, self.monsterKindM - 1 )
      self.foxAttackK = random.randint(0, 3) + self.foxLevelL
      if self.monsterAttackJ > self.foxAttackK :
        self.hitPointH = self.hitPointH - self.monsterAttackJ
        self.updateWin1()
        self.playSE(self.seList[6])##BadAnswer
        ####self.sayWin2fromENEMY(
        self.battleTurn = self.battleTurnConvSTOPfromENEMY
      else : ##ExitFromInfiniteLoop;;
        ####self.sayWin2fromENEMY(
        self.battleTurn = self.battleTurnConvSTOPfromENEMY