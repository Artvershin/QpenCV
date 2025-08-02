import numpy as np
import cv2
from enum import Enum

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from project import Project
from widgets.histogramwidget import HistogramWidget
from widgets.sliderlineedit import SliderLineEdit

from dialogs.dialogbase import DialogBase

class ThresholdDialog(DialogBase):

    def placeHistWidget(self):
        self.grid1.addWidget(self.hist1, 2, 0, 1, 4)

    def initGUI(self):
        self.resize(600, 400)

        # Simple Threshold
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
            QSizePolicy.Policy.Minimum,
            # QSizePolicy.Policy.Expanding
            QSizePolicy.Policy.Expanding
        )

        self.hist1 = HistogramWidget(self.currentImage)

        self.grid1 = QGridLayout()
        self.grid1.addWidget(self.rb_binary1, 0, 0)
        self.grid1.addWidget(self.rb_binaryinv1, 1, 0)
        self.grid1.addWidget(self.rb_tozero1, 0, 1)
        self.grid1.addWidget(self.rb_tozeroinv1, 1, 1)
        self.grid1.addWidget(self.rb_trunc1, 0, 2)
        self.grid1.addWidget(self.cb1, 1, 2)
        self.grid1.addWidget(self.btn_gray1, 0, 3, 2, 1)
        self.placeHistWidget()

        self.grid1.setRowStretch(0, 0)
        self.grid1.setRowStretch(1, 0)
        self.grid1.setRowStretch(3, 100)

        self.wid1 = QWidget()
        self.wid1.setLayout(self.grid1)

        # Adaptive Threshold
        self.tab2_rb_group_1 = QButtonGroup()
        self.tab2_rb_group_2 = QButtonGroup()

        self.tab2_rb_binary = QRadioButton("Binary")
        self.tab2_rb_binary.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tab2_rb_binary.setChecked(True)
        self.tab2_rb_group_1.addButton(self.tab2_rb_binary)
        self.tab2_rb_binary_inv = QRadioButton("Binary Inv")
        self.tab2_rb_binary_inv.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tab2_rb_group_1.addButton(self.tab2_rb_binary_inv)

        self.tab2_rb2_gaussian = QRadioButton("Gaussian")
        self.tab2_rb2_gaussian.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tab2_rb2_gaussian.setChecked(True)
        self.tab2_rb_group_2.addButton(self.tab2_rb2_gaussian)
        self.tab2_rb2_mean = QRadioButton("Mean")
        self.tab2_rb2_mean.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.tab2_rb_group_2.addButton(self.tab2_rb2_mean)

        mx = max(self.currentImage.shape[:2])
        if mx%2 == 0: mx -= 1
        self.tab2_sle_block_size = SliderLineEdit(3, mx, 2)
        self.tab2_sle_block_size.setValue(3)
        self.tab2_sle_C = SliderLineEdit(-255, 255)
        self.tab2_sle_C.setValue(0)

        self.btn_gray2 = QPushButton("Grayscale")
        self.btn_gray2.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_gray2.setSizePolicy(
            QSizePolicy.Policy.Minimum,
            # QSizePolicy.Policy.Expanding
            QSizePolicy.Policy.Expanding
        )

        self.grid2 = QGridLayout()
        self.grid2.addWidget(self.tab2_rb_binary, 0, 0)
        self.grid2.addWidget(self.tab2_rb_binary_inv, 0, 1)
        self.grid2.addWidget(self.tab2_rb2_gaussian, 1, 0)
        self.grid2.addWidget(self.tab2_rb2_mean, 1, 1)
        self.grid2.addWidget(self.tab2_sle_block_size, 2, 0, 1, 2)
        self.grid2.addWidget(self.tab2_sle_C, 3, 0, 1, 2)
        self.grid2.addWidget(self.btn_gray2, 0, 2, 4, 1)

        self.wid2 = QWidget()
        self.wid2.setLayout(self.grid2)

        self.tabs.addTab(self.wid1, "Simple")
        self.tabs.addTab(self.wid2, "Adaptive")

        self.cb1.toggled.connect(self.otsuToggled1)
        self.btn_gray1.clicked.connect(self.grayscale1)
        self.btn_gray2.clicked.connect(self.grayscale1)

    def __init__(self):
        self.currentImagePre = Project().img.copy()
        super().__init__("Convolution")
        self.currentImage = self.currentImagePre.copy()
        self.initGUI()
        self.paintImage()

    def otsuToggled1(self, val):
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
            self.placeHistWidget()

    def apply(self):
        if self.tabs.currentIndex() == 0:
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
        elif self.tabs.currentIndex() == 1:
            thresholdType = None
            adaptiveMode = None

            if self.tab2_rb_binary.isChecked():
                thresholdType = cv2.THRESH_BINARY
            else: thresholdType = cv2.THRESH_BINARY_INV

            if self.tab2_rb2_gaussian.isChecked():
                adaptiveMode = cv2.ADAPTIVE_THRESH_GAUSSIAN_C
            else: adaptiveMode = cv2.ADAPTIVE_THRESH_MEAN_C

            if len(self.currentImage.shape) == 3:
                im1 = cv2.adaptiveThreshold(self.currentImagePre[:, :, 0], 255, 
                                               adaptiveMode, thresholdType, 
                                               self.tab2_sle_block_size.value(), self.tab2_sle_C.value())
                im2 = cv2.adaptiveThreshold(self.currentImagePre[:, :, 1], 255, 
                                               adaptiveMode, thresholdType, 
                                               self.tab2_sle_block_size.value(), self.tab2_sle_C.value())
                im3 = cv2.adaptiveThreshold(self.currentImagePre[:, :, 2], 255, 
                                               adaptiveMode, thresholdType, 
                                               self.tab2_sle_block_size.value(), self.tab2_sle_C.value())
                self.currentImage = np.array(np.array([im1, im2, im3]).transpose(1, 2, 0)).copy()
            else:
                self.currentImage = cv2.adaptiveThreshold(self.currentImagePre, 255, 
                                               adaptiveMode, thresholdType, 
                                               self.tab2_sle_block_size.value(), self.tab2_sle_C.value())

            self.paintImage()

    def reset(self):
        self.currentImagePre = Project().img.copy()
        self.currentImage = self.currentImagePre.copy()
        self.paintImage()
        self.grid1.removeWidget(self.hist1)
        self.hist1.deleteLater()
        self.hist1 = HistogramWidget(self.currentImage)
        self.placeHistWidget()