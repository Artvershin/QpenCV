from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from widgets.cellnumberlineedit import CellNumberLineEdit

class CellNumberLineEditGrid(QWidget):

    def __init__(self, dim, sizeCell, minVal, maxVal):
        super().__init__()

        self.dim = dim
        self.sizeCell = sizeCell
        self.minVal = minVal
        self.maxVal = maxVal

        self.les = []
        for i in range(self.dim):
            temp = []
            for j in range(self.dim):
                le = CellNumberLineEdit(sizeCell, minVal, maxVal)
                temp.append(le)
            self.les.append(temp)

        self.grid = QGridLayout()
        for i in range(self.dim):
            for j in range(self.dim):
                self.grid.addWidget(self.les[i][j], i, j)
                
        self.grid.setHorizontalSpacing(0)
        self.grid.setVerticalSpacing(0)
        self.grid.setContentsMargins(QMargins(0, 0, 0, 0))

        self.setLayout(self.grid)

        self.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Fixed
        )
        # self.setFixedSize(self.sizeHint())

    def changeDim(self, dim):
        if self.dim == dim: return
        # self.layout().setSizeConstraint(
        #     QLayout.SizeConstraint.SetDefaultConstraint
        # )
        # self.setMinimumSize(0, 0)
        # self.setMaximumSize(
        #     QWIDGETSIZE_MAX,
        #     QWIDGETSIZE_MAX
        # )
        newles = []
        if dim > self.dim:
            for i in range(dim):
                temp = []
                for j in range(dim):
                    if i < self.dim and j < self.dim:
                        temp.append(self.les[i][j])
                    else:
                        le = CellNumberLineEdit(self.sizeCell, self.minVal, self.maxVal)
                        temp.append(le)
                newles.append(temp)
            for i in range(dim):
                for j in range(dim):
                    if i >= self.dim or j >= self.dim:
                        self.grid.addWidget(newles[i][j], i, j)
            self.les = newles
            self.dim = dim
        else:
            for i in range(self.dim):
                for j in range(self.dim):
                    if i >= dim or j >= dim:
                        self.grid.removeWidget(self.les[i][j])
                        self.les[i][j].deleteLater()
            for i in range(self.dim):
                temp = []
                for j in range(self.dim):
                    if i < self.dim and j < self.dim:
                        temp.append(self.les[i][j])
                    else:
                        del self.les[i][j]
                newles.append(temp)
            self.les = newles
            self.dim = dim
            # self.resize(self.minimumSize())

    def setValue(self, val: float, x, y):
        self.les[x][y].setText(str(val))

    def getMap(self):
        result = []
        for i in range(self.dim):
            temp = []
            for j in range(self.dim):
                val = self.les[i][j].text()
                val = float(val)
                temp.append(val)
            result.append(temp)
        return result