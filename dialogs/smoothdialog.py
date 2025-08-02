import cv2

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from dialogs.dialogbase import DialogBase

from widgets.mydoublevalidator import MyDoubleValidator
from widgets.sliderlineedit import  SliderLineEdit
from project import Project

class SmoothDialog(DialogBase):

    def initGUI(self):
        self.resize(600, 400)

        mx = max(self.currentImage.shape)
        if mx%2 == 0: mx -= 1

        self.lesl11 = SliderLineEdit(1, mx, 2, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl11.setValue(3)
        self.lesl11.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl11.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl11.lineedit.setMaximumWidth(40)

        self.lesl21 = SliderLineEdit(1, mx, 2, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl21.setValue(3)
        self.lesl21.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl21.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl21.lineedit.setMaximumWidth(40)

        self.lab11 = QLabel("Kernel Width")
        self.lab11.setWordWrap(True)

        self.lab21 = QLabel("Kernel Height")
        self.lab21.setWordWrap(True)

        self.cb1 = QCheckBox("Square kernel")
        self.cb1.setChecked(True)
        self.cb1.setTristate(False)
        self.cb1.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        self.grid1 = QGridLayout()
        self.grid1.addWidget(self.lab11, 0, 0)
        self.grid1.addWidget(self.lab21, 1, 0)
        self.grid1.addWidget(self.lesl11, 0, 1)
        self.grid1.addWidget(self.lesl21, 1, 1)
        self.grid1.addWidget(self.cb1, 0, 2)
        self.grid1.setColumnStretch(1, 100)

        self.wid1 = QWidget()
        self.wid1.setLayout(self.grid1)

        self.tabs.addTab(self.wid1, "Average")
        

        self.lesl12 = SliderLineEdit(1, mx, 2, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl12.setValue(3)
        self.lesl12.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl12.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl12.lineedit.setMaximumWidth(40)

        self.lesl22 = SliderLineEdit(1, mx, 2, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl22.setValue(3)
        self.lesl22.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl22.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl22.lineedit.setMaximumWidth(40)

        self.lab12 = QLabel("Kernel Width")
        self.lab12.setWordWrap(True)

        self.lab22 = QLabel("Kernel Height")
        self.lab22.setWordWrap(True)

        self.cb2 = QCheckBox("Square kernel")
        self.cb2.setChecked(True)
        self.cb2.setTristate(False)
        self.cb2.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        self.grid2 = QGridLayout()
        self.grid2.addWidget(self.lab12, 0, 0)
        self.grid2.addWidget(self.lab22, 1, 0)
        self.grid2.addWidget(self.lesl12, 0, 1)
        self.grid2.addWidget(self.lesl22, 1, 1)
        self.grid2.addWidget(self.cb2, 0, 2)
        self.grid2.setColumnStretch(1, 100)

        self.wid2 = QWidget()
        self.wid2.setLayout(self.grid2)

        self.tabs.addTab(self.wid2, "Gaussian")

        
        self.lesl13 = SliderLineEdit(1, 381, 2, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl13.setValue(3)
        self.lesl13.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl13.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl13.lineedit.setMaximumWidth(40)

        self.lab12 = QLabel("Kernel Size")
        self.lab12.setWordWrap(True)

        self.grid3 = QGridLayout()
        self.grid3.addWidget(self.lab12, 0, 0)
        self.grid3.addWidget(self.lesl13, 0, 1)

        self.wid3 = QWidget()
        self.wid3.setLayout(self.grid3)

        self.tabs.addTab(self.wid3, "Median")


        self.lesl14 = SliderLineEdit(1, 255, 1, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl14.setValue(3)
        self.lesl14.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl14.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl14.lineedit.setMaximumWidth(40)

        self.lesl24 = SliderLineEdit(1, 255, 1, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl24.setValue(3)
        self.lesl24.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl24.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl24.lineedit.setMaximumWidth(40)

        self.lesl34 = SliderLineEdit(-1, 99, 1, lineEditPosition=SliderLineEdit.LineEditPosition.RightOrBottom)
        self.lesl34.setValue(3)
        self.lesl34.slider.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl34.lineedit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.lesl34.lineedit.setMaximumWidth(40)

        self.lab14 = QLabel("Diameter")
        self.lab14.setWordWrap(True)

        self.lab24 = QLabel("Sigma Color")
        self.lab24.setWordWrap(True)

        self.lab34 = QLabel("Sigma Space")
        self.lab34.setWordWrap(True)

        # self.cb4 = QCheckBox("Square kernel")
        # self.cb4.setTristate(False)
        # self.cb4.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        self.grid4 = QGridLayout()
        self.grid4.addWidget(self.lab14, 0, 0)
        self.grid4.addWidget(self.lab24, 1, 0)
        self.grid4.addWidget(self.lab34, 2, 0)
        self.grid4.addWidget(self.lesl14, 0, 1)
        self.grid4.addWidget(self.lesl24, 1, 1)
        self.grid4.addWidget(self.lesl34, 2, 1)
        # self.grid4.addWidget(self.cb4, 0, 2)
        self.grid4.setColumnStretch(1, 100)

        self.wid4 = QWidget()
        self.wid4.setLayout(self.grid4)

        self.tabs.addTab(self.wid4, "Bilateral")

        self.cb1.toggled.connect(self.squareKernelToggled1)
        self.cb2.toggled.connect(self.squareKernelToggled2)
        # self.cb4.toggled.connect(self.squareKernelToggled1)

        self.lesl11.valueChanged.connect(self.valch11)
        self.lesl21.valueChanged.connect(self.valch12)

        self.lesl12.valueChanged.connect(self.valch21)
        self.lesl22.valueChanged.connect(self.valch22)
        
    def __init__(self):
        super().__init__("Smoothing")
        self.initGUI()
        self.paintImage()

    def squareKernelToggled1(self, val):
        if val:
            self.lesl21.setValue(self.lesl11.value())

    def squareKernelToggled2(self, val):
        if val:
            self.lesl22.setValue(self.lesl12.value())
    
    def valch11(self, val):
        if self.cb1.isChecked():
            self.lesl21.setValue(val)

    def valch12(self, val):
        if self.cb1.isChecked():
            self.lesl11.setValue(val)

    def valch21(self, val):
        if self.cb2.isChecked():
            self.lesl22.setValue(val)

    def valch22(self, val):
        if self.cb2.isChecked():
            self.lesl12.setValue(val)

    def apply(self):
        if self.tabs.currentIndex() == 0:
            self.currentImage = cv2.blur(Project().img, (self.lesl11.value(), self.lesl21.value()))
        elif self.tabs.currentIndex() == 1:
            self.currentImage = cv2.GaussianBlur(Project().img, (self.lesl12.value(), self.lesl22.value()), 0)
        elif self.tabs.currentIndex() == 2:
            self.currentImage = cv2.medianBlur(Project().img, self.lesl13.value())
        else:
            self.currentImage = cv2.bilateralFilter(Project().img, self.lesl34.value(), self.lesl14.value(), self.lesl24.value())
        
        self.paintImage()