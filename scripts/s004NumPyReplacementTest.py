#s004NumPyReplacementTest.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("TutorialSeason003")
lse.errToFile()
####
##tk.updateMainLabel("This Shows Now You Can Use NumPy on PeterJohn V4.")
###
####import numpy as np
##x = np.matrix([[1,2],[3,4]])
##y = np.matrix([[5,6],[7,7]])
##tk.title(str(x*y))
###
import os
lse.print("PYTHONHOME:"+os.environ.get("PYTHONHOME"))
lse.print("PYTHONPATH:"+os.environ.get("PYTHONPATH"))
lse.print("PATH:"+os.environ.get("PATH"))
###
tk.updateMainLabel("This Shows How to Use 'pjNumPyReplacement.py'.")
###
try :
  noop=0 # replace with you Code.
  ###import numpy as np
  ###from PIL import Image as im
except Exception as e :
  lse.printExc(e)
from pjNumPyReplacement import numpy as np
x = np.array([[1,2],[3,4]])
y = np.array([[5,6],[7,8]])
tk.title("x*y:"+str(x*y)+'\n')
tk.appendTitleLabel("x@y:"+str(x@y))

###
def gameLoop():
  noop = 0 ## Replace with your Code.
tk.startTimerFunctionAfter("TutorialSeason003:s004NumPyReplacementTest.gameLoop", 0.2)
