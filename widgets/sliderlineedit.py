from enum import Enum
import math

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from widgets.mydoublevalidator import MyDoubleValidator
from widgets.lineeditprev import LineEditPrev

class SliderLineEdit(QWidget):

    valueChanged = pyqtSignal(float)

    class LineEditPosition(Enum):
        LeftOrTop = 0
        RightOrBottom = 1
    
    def __init__(self, min, max, step=1, isfloat=False, decimals=0, orientation=Qt.Orientation.Horizontal, lineEditPosition=LineEditPosition.LeftOrTop):
        super().__init__()

        assert max > min

        min = round(min, decimals)
        max = round(max, decimals)
        step = round(step, decimals)
        assert step != 0
        if not isfloat: decimals = 0

        self.min = min
        self.max = max
        self.step = step
        self.isfloat = isfloat
        self.decimals = decimals
        self.orientation = orientation
        self.lineEditPosition = lineEditPosition

        self.slider = QSlider(orientation)
        self.slider.setMinimum(int(min * 10**decimals))
        self.slider.setMaximum(int(max * 10**decimals))
        self.slider.setSingleStep(int(step * 10**decimals))
        
        self.validator = None
        if isfloat:
            self.validator = MyDoubleValidator(min, max, decimals)
        else:
            self.validator = QIntValidator(min, max)

        # self.lineedit = QLineEdit()
        self.lineedit = LineEditPrev()
        self.lineedit.setValidator(self.validator)

        self.grid = QGridLayout()

        if orientation == Qt.Orientation.Horizontal:
            if lineEditPosition == self.LineEditPosition.LeftOrTop:
                self.lineedit.setAlignment(Qt.AlignmentFlag.AlignLeft)
                self.grid.addWidget(self.lineedit, 0, 0)
                self.grid.addWidget(self.slider, 0, 1)
            else:
                self.lineedit.setAlignment(Qt.AlignmentFlag.AlignRight)
                self.grid.addWidget(self.lineedit, 0, 1)
                self.grid.addWidget(self.slider, 0, 0)
        else:
            if lineEditPosition == self.LineEditPosition.LeftOrTop:
                self.grid.addWidget(self.lineedit, 0, 0)
                self.grid.addWidget(self.slider, 1, 0)
            else:
                self.grid.addWidget(self.lineedit, 1, 0)
                self.grid.addWidget(self.slider, 0, 0)

        self.setLayout(self.grid)

        self.slider.valueChanged.connect(self.__sliderValCh)
        self.lineedit.returnPressed.connect(lambda: self.__lineeditValCh(self.lineedit.text()))

        self.__valCh(self.min)

    def __isdgit(self, s):
        return s.replace('-','',1).replace('.','',1).isdigit()
    
    # def __settext(self, s):
    #     self.lineedit.setText(f"{s:.{self.decimals}f}")

    def __correct(self, val):
        mn = int(self.min * 10**self.decimals)
        vl = int(val * 10**self.decimals)
        sp = int(self.step * 10**self.decimals)
        ost = (vl - mn) % sp
        if ost != 0:
            if ost >= (sp // 2):
                vl += (sp - ost) 
            else:
                vl -= ost 
            val = vl / (10**self.decimals)

        if val < self.min: val = self.min
        if val > self.max: val = self.max

        return val

    def __lineeditValCh(self, val):
        if not self.__isdgit(val):
            val = 0.
        else:
            val = float(val)
        val = self.__correct(val)
        prev = self.lineedit.prevtext
        # prev = self.__coorect(self.slider.value())
        # print(str(val), prev)
        if str(val) == prev:
            self.lineedit.setText(prev)
            # self.__settext(prev)
            return
        self.lineedit.prevtext = f"{val:.{self.decimals}f}"
        self.__valCh(val)

    def __sliderValCh(self, val):
        val /= 10**self.decimals
        val = self.__correct(val)
        if self.__isdgit(self.lineedit.text()):
            if val == float(self.lineedit.text()):
                return
        self.__valCh(val)

    def __valCh(self, val):
        # self.__settext(val)
        # if self.isfloat:
        self.lineedit.setText(f"{val:.{self.decimals}f}")
        # else:
        #     self.lineedit.setText(str(int(val)))

        self.slider.valueChanged.disconnect()
        self.slider.setValue(int(val * 10**self.decimals))
        self.slider.valueChanged.connect(self.__sliderValCh)

        self.valueChanged.emit(val)

    def value(self):
        if self.__isdgit(self.lineedit.text()):
            if self.isfloat:
                return float(self.lineedit.text())
            else:
                return int(self.lineedit.text())
        else:
            return 0

    def setValue(self, val):
        val = round(val, self.decimals)
        val = self.__correct(val)
        if self.__isdgit(self.lineedit.text()):
            if val == float(self.lineedit.text()):
                return
        self.__valCh(val)

    def setMax(self, val: float):
        val = round(val, self.decimals)
        if val > self.min:
            self.max = val
            if self.__isdgit(self.lineedit.text()):
                v = float(self.lineedit.text())
                if v > val:
                    self.lineedit.prevtext = f"{val:.{self.decimals}f}"
                    self.__valCh(val)
            self.slider.setMaximum(int(self.max * 10**self.decimals))

    def setMin(self, val: float):
        val = round(val, self.decimals)
        if val < self.max:
            self.min = val
            if self.__isdgit(self.lineedit.text()):
                v = float(self.lineedit.text())
                if v < val:
                    self.lineedit.prevtext = f"{val:.{self.decimals}f}"
                    self.__valCh(val)
            self.slider.setMinimum(int(self.min * 10**self.decimals))