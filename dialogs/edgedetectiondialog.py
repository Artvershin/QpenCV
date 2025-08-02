import cv2
import numpy as np

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from dialogs.dialogbase import DialogBase

from widgets.sliderlineedit import SliderLineEdit
from widgets.histogramwidget import HistogramWidget

from project import Project

class EdgeDetectionDialog(DialogBase):

    def initGUI(self):

        # TAB1

        self.lab11 = QLabel("Kernel Size")
        self.lab11.setWordWrap(True)
        self.sle11 = SliderLineEdit(1, 31, 2)
        self.sle11.lineedit.setMaximumWidth(40)
        self.sle11.setValue(3)
        self.lab12 = QLabel("dX")
        self.sle12 = SliderLineEdit(0, 2, 1)
        self.sle12.lineedit.setMaximumWidth(40)
        self.sle12.setValue(1)
        self.lab13 = QLabel("dY")
        self.sle13 = SliderLineEdit(0, 2, 1)
        self.sle13.lineedit.setMaximumWidth(40)
        self.sle13.setValue(1)
        self.lab14 = QLabel("Delta")
        self.sle14 = SliderLineEdit(-99, 99, 1)
        self.sle14.lineedit.setMaximumWidth(40)
        self.sle14.setValue(0)

        # lh1 = QHBoxLayout()
        # lh1.addWidget(self.lab11)
        # lh1.addWidget(self.sle11)
        # lh1.setStretch(1, 100)
        # lh2 = QHBoxLayout()
        # lh2.addWidget(self.lab12)
        # lh2.addWidget(self.sle12)
        # lh2.setStretch(1, 100)
        # lh3 = QHBoxLayout()
        # lh3.addWidget(self.lab13)
        # lh3.addWidget(self.sle13)
        # lh3.setStretch(1, 100)
        # lh4 = QHBoxLayout()
        # lh4.addWidget(self.lab14)
        # lh4.addWidget(self.sle14)
        # lh4.setStretch(1, 100)

        self.grid1 = QGridLayout()
        # self.grid1.addLayout(lh1, 0, 0)
        # self.grid1.addLayout(lh2, 1, 0)
        # self.grid1.addLayout(lh3, 2, 0)
        # self.grid1.addLayout(lh4, 3, 0)
        self.grid1.addWidget(self.lab11, 0, 0)
        self.grid1.addWidget(self.sle11, 0, 1)
        self.grid1.addWidget(self.lab12, 1, 0)
        self.grid1.addWidget(self.sle12, 1, 1)
        self.grid1.addWidget(self.lab13, 2, 0)
        self.grid1.addWidget(self.sle13, 2, 1)
        self.grid1.addWidget(self.lab14, 3, 0)
        self.grid1.addWidget(self.sle14, 3, 1)
        self.grid1.setColumnStretch(1, 100)

        self.wid1 = QWidget()
        self.wid1.setLayout(self.grid1)
        self.tabs.addTab(self.wid1, "Sobel")

        self.sle11.valueChanged.connect(self.ksChanged1)
        self.sle12.valueChanged.connect(self.sle2Changed1)
        self.sle13.valueChanged.connect(self.sle3Changed1)

        # TAB2

        self.lab21 = QLabel("Kernel Size")
        self.sle21 = SliderLineEdit(1, 31, 2)
        self.sle21.lineedit.setMaximumWidth(40)
        self.sle21.setValue(1)
        self.lab22 = QLabel("Delta")
        self.sle22 = SliderLineEdit(-99, 99, 1)
        self.sle22.lineedit.setMaximumWidth(40)
        self.sle22.setValue(0)

        self.grid2 = QGridLayout()
        self.grid2.addWidget(self.lab21, 0, 0)
        self.grid2.addWidget(self.sle21, 0, 1)
        self.grid2.addWidget(self.lab22, 1, 0)
        self.grid2.addWidget(self.sle22, 1, 1)
        self.grid2.setColumnStretch(1, 100)

        self.wid2 = QWidget()
        self.wid2.setLayout(self.grid2)
        self.tabs.addTab(self.wid2, "Laplacian")

        # TAB3
        self.lab3 = QLabel("Aperture Size")
        self.lab3.setWordWrap(True)
        self.sle3 = SliderLineEdit(3, 7, 2)
        self.sle3.lineedit.setMaximumWidth(40)
        self.sle3.setValue(3)
        self.cb3 = QCheckBox("L2gradient")
        self.hist31 = HistogramWidget(self.currentImage)
        self.hist31.setSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Minimum
        )
        self.hist32 = HistogramWidget(self.currentImage)
        self.hist32.setSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Minimum
        )

        self.hl3 = QHBoxLayout()
        self.hl3.addWidget(self.lab3)
        self.hl3.addWidget(self.sle3)

        self.grid3 = QGridLayout()
        self.grid3.addLayout(self.hl3, 0, 0)
        self.grid3.addWidget(self.cb3, 0, 1)
        self.grid3.addWidget(self.hist31, 1, 0)
        self.grid3.addWidget(self.hist32, 1, 1)

        self.wid3 = QWidget()
        self.wid3.setLayout(self.grid3)
        self.tabs.addTab(self.wid3, "Canny")


    def __init__(self):
        self.currentImagePre = Project().img.copy()
        super().__init__("Edge Detection")
        self.currentImage = self.currentImagePre.copy()
        self.btn_gray = QPushButton("Grayscale")
        self.btn_gray.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding,
        )
        self.btn_gray.setFocusPolicy(
            Qt.FocusPolicy.NoFocus
        )
        self.maingrid.addWidget(self.tabs, 0, 0)
        self.maingrid.addWidget(self.btn_gray, 0, 1)
        self.maingrid.addWidget(self.btn_apply, 1, 0, 1, 2)
        self.maingrid.addWidget(self.btn_reset, 2, 0, 1, 2)
        self.maingrid.addWidget(self.image, 3, 0, 1, 2)
        self.maingrid.addWidget(self.btn_ok, 4, 0, 1, 2)
        self.maingrid.setColumnStretch(0, 100)
        self.btn_gray.clicked.connect(self.grayscale)
        self.initGUI()
        self.paintImage()

    def ksChanged1(self, val):
        self.sle12.setMax(val - 1)
        self.sle13.setMax(val - 1)

    def sle2Changed1(self, val):
        if val == 0:
            if self.sle13.value() == 0:
                self.sle13.setValue(1)

    def sle3Changed1(self, val):
        if val == 0:
            if self.sle12.value() == 0:
                self.sle12.setValue(1)

    def grayscale(self):
        if len(self.currentImage.shape) == 2: return
        self.currentImagePre = cv2.cvtColor(self.currentImage, cv2.COLOR_BGR2GRAY)
        self.currentImage = self.currentImagePre.copy()
        self.grid3.removeWidget(self.hist31)
        self.grid3.removeWidget(self.hist32)
        del self.hist31
        del self.hist32
        self.hist31 = HistogramWidget(self.currentImage)
        self.hist32 = HistogramWidget(self.currentImage)
        self.grid3.addWidget(self.hist31, 1, 0)
        self.grid3.addWidget(self.hist32, 1, 1)
        self.paintImage()
    
    def apply(self):
        if self.tabs.currentIndex() == 0:
            ksize = self.sle11.value()
            dx = self.sle12.value()
            dy = self.sle13.value()
            delta = self.sle14.value()
            if len(self.currentImagePre.shape) == 2:
                self.currentImage = cv2.Sobel(self.currentImagePre, cv2.CV_64F, dx=dx, dy=dy, ksize=ksize, delta=delta)
            else:
                ims = []
                for ch in range(self.currentImagePre.shape[-1]):
                    im = cv2.Sobel(self.currentImagePre[:, :, ch], cv2.CV_64F, dx=dx, dy=dy, ksize=ksize, delta=delta)
                    ims.append(im)
                self.currentImage = np.array(ims).transpose(1, 2, 0).copy()
        elif self.tabs.currentIndex() == 1:
            ksize = self.sle21.value()
            delta = self.sle22.value()
            if len(self.currentImagePre.shape) == 2:
                self.currentImage = cv2.Laplacian(self.currentImagePre, cv2.CV_64F, ksize=ksize, delta=delta)
            else:
                ims = []
                for ch in range(self.currentImagePre.shape[-1]):
                    im = cv2.Laplacian(self.currentImagePre[:, :, ch], cv2.CV_64F, ksize=ksize, delta=delta)
                    ims.append(im)
                self.currentImage = np.array(ims).transpose(1, 2, 0).copy()
        elif self.tabs.currentIndex() == 2:
            tr1 = self.hist31.thresholds
            tr2 = self.hist32.thresholds
            aps = self.sle3.value()
            l2g = self.cb3.isChecked()
            if len(self.currentImagePre.shape) == 2:
                self.currentImage = cv2.Canny(self.currentImagePre, tr1[0], tr2[0], apertureSize=aps, L2gradient=l2g)
            else:
                ims = []
                for ch in range(self.currentImagePre.shape[-1]):
                    im = cv2.Canny(self.currentImagePre[:, :, ch], tr1[ch], tr2[ch], apertureSize=aps, L2gradient=l2g)
                    ims.append(im)
                self.currentImage = np.array(ims).transpose(1, 2, 0).copy()
        self.currentImage = np.uint8(self.currentImage)
        self.paintImage()

    def reset(self):
        if len(self.currentImagePre.shape) != len(Project().img.shape):
            self.grid3.removeWidget(self.hist31)
            self.grid3.removeWidget(self.hist32)
            del self.hist31
            del self.hist32
            self.hist31 = HistogramWidget(Project().img)
            self.hist32 = HistogramWidget(Project().img)
            self.grid3.addWidget(self.hist31, 1, 0)
            self.grid3.addWidget(self.hist32, 1, 1)
        self.currentImagePre = Project().img.copy()
        self.currentImage = self.currentImagePre.copy()
        self.paintImage()