import cv2
import numpy as np

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from project import Project

class ColorSpacesDialog(QDialog):

    def initGUI(self):
        self.setModal(True)
        self.setWindowTitle("Convolution")
        # self.resize(600, 400)
        
        self.btns = []
        for i in range(len(self.colorspacesnames)):
            btn = QPushButton(self.colorspacesnames[i])
            btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            btn.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Expanding
            )
            self.btns.append(btn)

        self.image = QLabel()
        self.image.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self.paintImage()

        self.btn_ok = QPushButton("OK")
        self.btn_ok.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_ok.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.grid = QGridLayout()
        for i in range(len(self.colorspacesnames)):
            self.grid.addWidget(self.btns[i], i//5, i%5)
        self.grid.addWidget(self.image, len(self.colorspacesnames)//5 + 1, 0, 1, 5)
        self.grid.addWidget(self.btn_ok, len(self.colorspacesnames)//5 + 2, 0, 1, 5)
        self.grid.setRowStretch(len(self.colorspacesnames)//5 + 1, 100)

        self.setLayout(self.grid)
        for i in range(len(self.colorspacesnames)):
            self.btns[i].clicked.connect(lambda _, i=i: self.changeColorSpace(i))

        self.btn_ok.clicked.connect(self.ok)

    def __init__(self):
        super().__init__()
        assert Project().isValid()
        self.currentImage = Project().img.copy()
        self.colorspacesnames = ['GRAY', 'HLS', 'HLS_FULL', 'HSV', 'HSV_FULL', 'LAB', 'LUV', 'XYZ', 'YCrCb', 'YUV']
        self.colorspaces = [cv2.COLOR_BGR2GRAY, cv2.COLOR_BGR2HLS, cv2.COLOR_BGR2HLS_FULL, cv2.COLOR_BGR2HSV,
                            cv2.COLOR_BGR2HSV_FULL, cv2.COLOR_BGR2LAB, cv2.COLOR_BGR2LUV, cv2.COLOR_BGR2XYZ,
                            cv2.COLOR_BGR2YCrCb, cv2.COLOR_BGR2YUV]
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

    def changeColorSpace(self, ind):
        # flag = None
        # exec(f"flag = cv2.COLOR_BGR2{flag}")
        flag = self.colorspaces[ind]
        self.currentImage = cv2.cvtColor(Project().img, flag)
        self.paintImage()

    def ok(self):
        if np.array_equal(self.currentImage, Project().img): return
        Project().history.append(("Colorspace", Project().img))
        Project().img = self.currentImage
        self.accept()