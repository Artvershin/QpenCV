import numpy as np

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from project import Project

class DialogBase(QDialog):

    def __init__(self, name):
        super().__init__()
        assert Project().isValid()
        self.name = name
        self.currentImage = Project().img.copy()
        
        self.setModal(True)
        self.setWindowTitle(self.name)
        
        self.tabs = QTabWidget()

        self.btn_apply = QPushButton("Apply")
        self.btn_apply.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_apply.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_reset.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_ok = QPushButton("OK")
        self.btn_ok.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_ok.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.image = QLabel()
        self.image.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.maingrid = QGridLayout()
        self.maingrid.addWidget(self.tabs, 0, 0)
        self.maingrid.addWidget(self.btn_apply, 1, 0)
        self.maingrid.addWidget(self.btn_reset, 2, 0)
        self.maingrid.addWidget(self.image, 3, 0)
        self.maingrid.addWidget(self.btn_ok, 4, 0)
        self.maingrid.setRowStretch(3, 100)
        self.setLayout(self.maingrid)

        self.btn_apply.clicked.connect(self.apply)
        self.btn_reset.clicked.connect(self.reset)
        self.btn_ok.clicked.connect(self.ok)

    def paintImage(self):
        channels = 3 if len(self.currentImage.shape) == 3 else 1
        format = QImage.Format.Format_RGB888 if channels == 3 else QImage.Format.Format_Grayscale8
        data = np.array(self.currentImage[:, :, ::-1]).data if channels == 3 else self.currentImage.data
        qImg = QImage(data, self.currentImage.shape[1], self.currentImage.shape[0], self.currentImage.shape[1]*1*channels, format)
        pixmap = QPixmap()
        pixmap.convertFromImage(qImg, Qt.ImageConversionFlag.ColorOnly)
        pixmap = pixmap.scaled(self.image.size())
        self.image.setPixmap(pixmap)

    def apply(self):
        pass
            
    def reset(self):
        self.currentImage = Project().img.copy()
        self.paintImage()

    def ok(self):
        if np.array_equal(self.currentImage, Project().img): return
        Project().history.append((self.name, Project().img))
        Project().img = self.currentImage
        self.accept()