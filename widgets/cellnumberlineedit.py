from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from widgets.mydoublevalidator import MyDoubleValidator

class CellNumberLineEdit(QLineEdit):

    def __init__(self, size, min, max):
        super().__init__()

        self.min = min
        self.max = max

        self.setFixedSize(size, size)
        self.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Fixed
        )
        # font = self.font()
        # font.setPointSize(12)
        # font.setBold(True)
        # self.setFont(font)
        self.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        validator = MyDoubleValidator(min, max, 2)
        self.setValidator(validator)
        self.textEdited.connect(self.checkVal)
        self.setText("0")

    def checkVal(self):
        val = self.text()
        if val == "":
            self.setText("0")
            return
        elif val == "-":
            self.setText("-0")
            return
        elif val == ".":
            self.setText("0.")
            return
        elif val == "-.":
            self.setText("-0.")
            return
        if val.replace('.','',1).isdigit():
            val = float(val)
            if val < self.min:
                self.setText(str(self.min))
            elif val > self.max:
                self.setText(str(self.max))