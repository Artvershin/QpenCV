import cv2
import numpy as np

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from dialogs.dialogbase import DialogBase

from widgets.sliderlineedit import SliderLineEdit

from project import Project

class MorphologicalDialog(DialogBase):

    def initGUI(self):

        for i in range(self.tabs.count() - 1, -1, -1):
            print(i)
            self.tabs.removeTab(i)

        self.channels = 1
        if len(self.currentImagePre.shape) == 3:
            self.channels = self.currentImagePre.shape[-1]

        self.tabswidgets = []
        self.sless = []
        self.chks = []
        self.rbss = []

        for ch in range(self.channels):
            lab1 = QLabel("Kernel Width")
            lab1.setWordWrap(True)
            lab2 = QLabel("Kernel height")
            lab2.setWordWrap(True)
            sle1 = SliderLineEdit(1, 99, 2)
            sle1.lineedit.setMaximumWidth(40)
            sle1.setValue(3)
            sle2 = SliderLineEdit(1, 99, 2)
            sle2.lineedit.setMaximumWidth(40)
            sle2.setValue(3)
            
            sles = [sle1, sle2]
            self.sless.append(sles)

            chk = QCheckBox("Square Kernel")
            chk.setChecked(True)
            self.chks.append(chk)

            rb1 = QRadioButton("Erosion")
            rb2 = QRadioButton("Dilation")
            rb3 = QRadioButton("Opening")
            rb4 = QRadioButton("Closing")
            rb5 = QRadioButton("Gradient")
            rb6 = QRadioButton("TopHat")
            rb7 = QRadioButton("BlackHat")
            rb1.setChecked(True)

            rbs = [rb1, rb2, rb3, rb4, rb5, rb6, rb7]
            self.rbss.append(rbs)

            rbl = QHBoxLayout()
            for r in rbs:
                rbl.addWidget(r)

            grid = QGridLayout()
            grid.addWidget(lab1, 0, 0)
            grid.addWidget(lab2, 1, 0)
            grid.addWidget(sle1, 0, 1)
            grid.addWidget(sle2, 1, 1)
            grid.addWidget(chk, 0, 2)
            grid.addLayout(rbl, 2, 0, 1, 3)

            wid = QWidget()
            wid.setLayout(grid)
            self.tabswidgets.append(wid)

            chk.toggled.connect(lambda v, ch=ch: self.squareToggled(v, ch))
            sle1.valueChanged.connect(lambda v, ch=ch: self.sliderValCh(v, ch, 0))
            sle2.valueChanged.connect(lambda v, ch=ch: self.sliderValCh(v, ch, 1))
            for n, r in enumerate(rbs):
                r.toggled.connect(lambda v, ch=ch, n=n: self.rbToggled(v, ch, n))

        for i, w in enumerate(self.tabswidgets):
            self.tabs.addTab(w, f"Channel {i}")

    def __init__(self):
        self.currentImagePre = Project().img.copy()
        super().__init__("Morphological")
        self.currentImage = self.currentImagePre.copy()
        self.btn_gray = QPushButton("Grayscale")
        self.btn_gray.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding,
        )
        self.btn_gray.setFocusPolicy(
            Qt.FocusPolicy.NoFocus
        )

        self.cheqker = QCheckBox("Equal Kernels")
        self.cheqmode = QCheckBox("Equal Mods")

        laych = QHBoxLayout()
        laych.addWidget(self.cheqker)
        laych.addWidget(self.cheqmode)

        self.maingrid.addLayout(laych, 0, 0, 1, 2)
        self.maingrid.addWidget(self.tabs, 1, 0)
        self.maingrid.addWidget(self.btn_gray, 1, 1)
        self.maingrid.addWidget(self.btn_apply, 2, 0, 1, 2)
        self.maingrid.addWidget(self.btn_reset, 3, 0, 1, 2)
        self.maingrid.addWidget(self.image, 4, 0, 1, 2)
        self.maingrid.addWidget(self.btn_ok, 5, 0, 1, 2)
        self.maingrid.setColumnStretch(0, 100)

        self.btn_gray.clicked.connect(self.grayscale)
        self.cheqker.toggled.connect(self.chEqKerToggled)
        self.cheqmode.toggled.connect(self.chEqModeToggled)

        self.initGUI()
        self.paintImage()

    def chEqKerToggled(self, val):
        if val:
            cur = self.tabs.currentIndex()

            for i in range(self.channels):
                if i != cur:
                    self.chks[i].setChecked(self.chks[cur].isChecked())

            v1 = self.sless[cur][0].value()
            v2 = self.sless[cur][1].value()
            for i in range(self.channels):
                if i != cur:
                    self.sless[i][0].setValue(v1)
                    self.sless[i][1].setValue(v2)

    def chEqModeToggled(self, val):
        if val:
            cur = self.tabs.currentIndex()
            n = None
            for i, r in enumerate(self.rbss[cur]):
                if r.isChecked():
                    n = i
            for i in range(self.channels):
                if i != cur:
                    self.rbss[i][n].setChecked(True)

    def rbToggled(self, val, ch, n):
        if not self.cheqmode.isChecked(): return
        if val:
            for i in range(self.channels):
                if i != ch:
                    self.rbss[i][n].setChecked(True)

    def squareToggled(self, val, ch):
        if self.cheqker.isChecked():
            for i in range(self.channels):
                if i != ch:
                    self.chks[i].setChecked(val)
        if val:
            self.sless[ch][1].setValue(self.sless[ch][0].value())
            if self.cheqker.isChecked():
                for i in range(self.channels):
                    if i != ch:
                        self.sless[i][1].setValue(self.sless[ch][1].value())

    def sliderValCh(self, val, ch, ind):
        if self.chks[ch].isChecked():
            self.sless[ch][1 - ind].setValue(val)
            if self.cheqker.isChecked():
                for i in range(self.channels):
                    if i != ch:
                        self.sless[i][0].setValue(val)
                        self.sless[i][1].setValue(val)

    def grayscale(self, _):
        if self.channels == 1: return
        self.currentImagePre = cv2.cvtColor(self.currentImage, cv2.COLOR_BGR2GRAY)
        self.currentImage = self.currentImagePre.copy()
        self.paintImage()
        self.initGUI()

    def apply(self):
        flags = [cv2.MORPH_ERODE, cv2.MORPH_DILATE, cv2.MORPH_OPEN,
                 cv2.MORPH_CLOSE, cv2.MORPH_GRADIENT, cv2.MORPH_TOPHAT,
                 cv2.MORPH_BLACKHAT]
        kss = []
        for sles in self.sless:
            ks = (sles[0].value(), sles[1].value())
            kss.append(ks)
        chks = []
        for rbs in self.rbss:
            for i, r in enumerate(rbs):
                if r.isChecked():
                    chks.append(i)
        if self.channels != 1:
            ims = []
            for ch in range(self.channels):
                im = cv2.morphologyEx(self.currentImagePre[:, :, ch], 
                        flags[chks[ch]], np.ones((kss[ch][0], kss[ch][1]), np.uint8))
                ims.append(im)
            self.currentImage = np.array(ims).transpose(1, 2, 0).copy()
        else:
            self.currentImage = cv2.morphologyEx(self.currentImagePre, 
                    flags[chks[0]], np.ones((kss[0][0], kss[0][1]), np.uint8))
        self.paintImage()

    def reset(self):
        chs1, chs2 = 1, 1
        if len(self.currentImagePre.shape) == 3:
            chs1 = self.currentImagePre.shape[-1]
        if len(Project().img.shape) == 3:
            chs2= Project().img.shape[-1]
        self.currentImagePre = Project().img.copy()
        self.currentImage = self.currentImagePre.copy()
        self.paintImage()
        if chs1 != chs2: self.initGUI()

