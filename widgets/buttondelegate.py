from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

class ButtonDelegate(QItemDelegate):

    def __init__(self):
        super().__init__()

    def paint(self, painter, option, index):
        btn = QPushButton("del")
        r = option.rect
        x = r.left() + r.width() - 30
        y = r.top()
        w = 30
        h = 30
        btn.rect = QRect(x, y, w, h)
        QApplication.style().drawControl(
            QStyle.ControlElement.CE_PushButton,
            option,
            painter,
            btn
        )