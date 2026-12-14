#s006MMLshepherd.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
###lse.setProjectName("TutorialSeason003")
lse.errToFile()
####
tk.updateMainLabel("pjMMLshepherd Demo; it uses Two API;\n" +
   "1)sound.startNote(midiChannel,midiNote,midiVelocity)\n" +
   "2)sound.stopNote(midiChannel,midiNote)\n" +
   "Check 'pjMMLshepherd.py'.\n" )
import threading
import time ##for time.sleep();;;
####import asyncio
import re
####
####from pjPlayMML import playMML,playEachMML,getNum
####from pjPlayMMLThread import playMML

# Example; Send Multi Channel ( Melody, Chord Etc ) as List;
##20 PRINT "Pictures at an Exhibition - Promenade"
tk.title( " SongName; 'Pictures at an Exhibition - Promenade'\n" )
##30 'CH1: Melody
melody="O5 L4 G F B- >C8 D8< B-8 >C8 D8< B- F G F B- >C8 D8< B-8 >C8 D8< B- F G F B- >C8 D8< G F B- >C8 D8< B- F G F B- >C D C <B-8 A8 B-2"
##50 'CH2: Harmony
harmony="O4 L4 D D D E- F D E- F D D D D E- F D E- F D D D E- F D E- F D D D E- F E- D C D2"
## 'CH3: Bass
bass="O3 L4 G B- G C D G C D G B- G B- G C D G C D G B- G C D G C D G B- G C D G F G2"
###for Testing;;
tk.title( " SongName; 'for Testing'\n" )
melody="O5L4CDG2"
harmony="O4L4CDE2"
bass="O3L4CDC2"
####
from pjMMLshepherd import pjMMLshepherdClass
####
MMLshepherd = pjMMLshepherdClass()
MMLshepherd.setMMLlist([
    melody,harmony,bass
  ])
####
def gameLoop() :
  if MMLshepherd.isAnyMMLsheepRunning() :
    MMLshepherd.gameLoop()
  else :
    tk.title(f"Today's Performance has Finished.")
####
tk.startTimerFunctionAfter(
"TutorialSeason003:s006MMLshepherd.gameLoop", 0.1)
####