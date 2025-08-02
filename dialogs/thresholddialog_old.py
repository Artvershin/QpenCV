import numpy as np
import cv2
from enum import Enum

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from project import Project
from widgets.histogramwidget import HistogramWidget

class ThresholdDialog(QDialog):
    
    def initGUI(self):
        self.setModal(True)
        self.setWindowTitle("Convolution")
        self.resize(600, 400)

        self.tabs = QTabWidget()

        self.rb_binary1 = QRadioButton("Binary")
        self.rb_binary1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.rb_binary1.setChecked(True)
        self.rb_tozero1 = QRadioButton("To Zero")
        self.rb_tozero1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.rb_trunc1 = QRadioButton("Trunc")
        self.rb_trunc1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.rb_binaryinv1 = QRadioButton("Binary Inv")
        self.rb_binaryinv1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.rb_tozeroinv1 = QRadioButton("To Zero Inv")
        self.rb_tozeroinv1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        
        self.cb1 = QCheckBox("Otsu")
        self.cb1.setTristate(False)
        self.cb1.setLayoutDirection(Qt.LayoutDirection.RightToLeft)

        self.btn_gray1 = QPushButton("Grayscale")
        self.btn_gray1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_gray1.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_apply1 = QPushButton("Apply")
        self.btn_apply1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_apply1.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_reset1 = QPushButton("Reset")
        self.btn_reset1.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_reset1.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_ok = QPushButton("OK")
        self.btn_ok.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_ok.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.hist1 = HistogramWidget(self.currentImage)

        self.image = QLabel()
        self.image.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self.paintImage()

        self.grid1 = QGridLayout()
        self.grid1.addWidget(self.rb_binary1, 0, 0)
        self.grid1.addWidget(self.rb_binaryinv1, 1, 0)
        self.grid1.addWidget(self.rb_tozero1, 0, 1)
        self.grid1.addWidget(self.rb_tozeroinv1, 1, 1)
        self.grid1.addWidget(self.rb_trunc1, 0, 2)
        self.grid1.addWidget(self.cb1, 1, 2)
        self.grid1.addWidget(self.btn_gray1, 0, 3, 2, 1)
        self.grid1.addWidget(self.btn_apply1, 0, 4, 2, 1)
        self.grid1.addWidget(self.btn_reset1, 0, 5, 2, 1)
        self.grid1.addWidget(self.hist1, 2, 0, 1, 6)

        self.grid1.setRowStretch(0, 0)
        self.grid1.setRowStretch(1, 0)
        self.grid1.setRowStretch(2, 30)
        self.grid1.setRowStretch(3, 70)

        # self.grid1.setHorizontalSpacing(0)
        # self.grid1.setVerticalSpacing(0)
        # self.grid1.setContentsMargins(QMargins(0, 0, 0, 0))

        self.wid1 = QWidget()
        self.wid1.setLayout(self.grid1)

        self.tabs.addTab(self.wid1, "Simple")

        lay = QVBoxLayout()
        lay.addWidget(self.tabs)
        lay.addWidget(self.image)
        lay.addWidget(self.btn_ok)
        self.setLayout(lay)

        self.cb1.toggled.connect(self.otsuToggled)

        self.btn_gray1.clicked.connect(self.grayscale1)
        self.btn_reset1.clicked.connect(self.reset1)
        self.btn_apply1.clicked.connect(self.apply1)
        self.btn_ok.clicked.connect(self.ok)

    def __init__(self):
        super().__init__()
        assert Project().isValid()
        self.currentImagePre = Project().img.copy()
        self.currentImage = self.currentImagePre.copy()
        self.initGUI()

    def paintImage(self):
        channels = 3 if len(self.currentImage.shape) == 3 else 1
        format = QImage.Format.Format_RGB888 if channels == 3 else QImage.Format.Format_Grayscale8
        data = np.array(self.currentImage[:, :, ::-1]).data if channels == 3 else self.currentImage.data
        qImg = QImage(data, self.currentImage.shape[1], self.currentImage.shape[0], self.currentImage.shape[1]*1*channels, format)
        pixmap = QPixmap()
        pixmap.convertFromImage(qImg, Qt.ImageConversionFlag.ColorOnly)
        pixmap = pixmap.scaled(self.image.size())
        self.image.setPixmap(pixmap)

    def otsuToggled(self, val):
        if val == False:
            self.hist1.mySetEnabled(True)

    def grayscale1(self):
        if len(self.currentImage.shape) == 3:
            self.currentImagePre = cv2.cvtColor(self.currentImage, cv2.COLOR_BGR2GRAY)
            self.currentImage = self.currentImagePre.copy()
            self.paintImage()
            self.grid1.removeWidget(self.hist1)
            self.hist1.deleteLater()
            self.hist1 = HistogramWidget(self.currentImage)
            self.grid1.addWidget(self.hist1, 2, 0, 1, 6)

    def apply1(self):
        flag = None
        if self.rb_binary1.isChecked():
            flag = cv2.THRESH_BINARY
        elif self.rb_binaryinv1.isChecked():
            flag = cv2.THRESH_BINARY_INV
        elif self.rb_tozero1.isChecked():
            flag = cv2.THRESH_TOZERO
        elif self.rb_tozeroinv1.isChecked():
            flag = cv2.THRESH_TOZERO_INV
        else:
            flag = cv2.THRESH_TRUNC

        if self.cb1.checkState() == Qt.CheckState.Checked:
            flag |= cv2.THRESH_OTSU
            self.hist1.mySetEnabled(False)
            if len(self.currentImage.shape) == 3:
                th1, im1 = cv2.threshold(self.currentImagePre[:, :, 0], 0, 255, flag)
                th2, im2 = cv2.threshold(self.currentImagePre[:, :, 1], 0, 255, flag)
                th3, im3 = cv2.threshold(self.currentImagePre[:, :, 2], 0, 255, flag)
                self.hist1.setThreshold(round(th1), 0)
                self.hist1.setThreshold(round(th2), 1)
                self.hist1.setThreshold(round(th3), 2)
                self.currentImage = np.array([im1, im2, im3]).transpose(1, 2, 0).copy()
            else:
                th, self.currentImage = cv2.threshold(self.currentImagePre, 0, 255, flag)
                self.hist1.setThreshold(round(th), 0)
        else:
            self.hist1.mySetEnabled(True)
            if len(self.currentImage.shape) == 3:
                th1, th2, th3 = self.hist1.thresholds
                _, im1 = cv2.threshold(self.currentImagePre[:, :, 0], th1, 255, flag)
                _, im2 = cv2.threshold(self.currentImagePre[:, :, 1], th2, 255, flag)
                _, im3 = cv2.threshold(self.currentImagePre[:, :, 2], th3, 255, flag)
                self.currentImage = np.array(np.array([im1, im2, im3]).transpose(1, 2, 0)).copy()
            else:
                th = self.hist1.thresholds[0]
                _, self.currentImage = cv2.threshold(self.currentImagePre, th, 255, flag)
        self.paintImage()
            
    def reset1(self):
        self.currentImagePre = Project().img.copy()
        self.currentImage = self.currentImagePre.copy()
        self.paintImage()
        self.grid1.removeWidget(self.hist1)
        self.hist1.deleteLater()
        self.hist1 = HistogramWidget(self.currentImage)
        self.grid1.addWidget(self.hist1, 2, 0, 1, 6)

    def ok(self):
        Project().history.append(("Threshold", Project().img))
        Project().img = self.currentImage
        self.accept()