import numpy as np
import cv2

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from globals import SIZE_CELL
from widgets.cellnumberlineeditgrid import CellNumberLineEditGrid
from project import Project
from widgets.mydoublevalidator import MyDoubleValidator

class ConvolutionDialog(QDialog):

    def initGUI(self):
        self.setModal(True)
        self.setWindowTitle("Convolution")
        self.resize(600, 400)

        self.kernelDim = 3
        self.kernelMinVal = -99
        self.kernelMaxVal = 99

        self.kernel = CellNumberLineEditGrid(self.kernelDim, SIZE_CELL, self.kernelMinVal, self.kernelMaxVal)
        # for i in range(self.kernelDim):
        #     for j in range(self.kernelDim):
        #         self.kernel.setValue(1, i, j)

        self.sb = QSpinBox()
        self.sb.setMinimum(2)
        self.sb.setMaximum(9)
        self.sb.setValue(self.kernelDim)
        self.sb.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        self.le_koef = QLineEdit()
        validator = MyDoubleValidator(self.kernelMinVal, self.kernelMaxVal, 9)
        self.le_koef.setValidator(validator)
        self.le_koef.setText("1")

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

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_reset.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.btn_apply = QPushButton("Apply")
        self.btn_apply.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_apply.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        
        self.grid = QGridLayout()
        self.grid.addWidget(self.image, 0, 0, 6, 1)
        self.grid.addWidget(self.sb, 0, 1)
        self.grid.addWidget(self.le_koef, 1, 1)
        self.grid.addWidget(self.kernel, 2, 1)
        self.grid.addWidget(self.btn_apply, 3, 1)
        self.grid.addWidget(self.btn_reset, 4, 1)
        self.grid.addWidget(self.btn_ok, 5, 1)

        self.grid.setRowStretch(0, 0)
        self.grid.setRowStretch(1, 100)
        self.grid.setRowStretch(2, 0)
        self.grid.setRowStretch(3, 0)
        self.grid.setRowStretch(4, 0)
        self.grid.setRowStretch(5, 0)

        self.setLayout(self.grid)
        # self.setFixedSize(self.sizeHint())

        self.sb.valueChanged.connect(self.kernel.changeDim)
        self.btn_apply.clicked.connect(self.applyKernel)
        self.btn_reset.clicked.connect(self.resetKernel)
        self.btn_ok.clicked.connect(self.ok)

    def __init__(self):
        super().__init__()
        assert Project().isValid()
        self.currentImage = Project().img.copy()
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

    def applyKernel(self):
        # print("A")
        kermap = self.kernel.getMap()
        kermap = np.array(kermap)
        koef = float(self.le_koef.text())
        kermap *= koef
        # print(kermap)
        newimg = cv2.filter2D(self.currentImage, -1, kermap)
        # print(np.all(newimg == self.currentImage))
        self.currentImage = newimg
        # self.currentImage = np.zeros_like(self.currentImage)
        self.paintImage()

    def resetKernel(self):
        self.currentImage = Project().img
        self.paintImage()

    def ok(self):
        if np.array_equal(self.currentImage, Project().img): return
        Project().history.append(("Convolution", Project().img))
        Project().img = self.currentImage
        self.accept()

# if __name__ == "__main__":
#     app = QApplication([])
#     window = ConvolutionDialog()
#     window.show()
#     app.exec()
        