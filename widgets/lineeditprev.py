from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *


class LineEditPrev(QLineEdit):

    def __init__(self):
        super().__init__()
        self.prevtext = None

    def focusInEvent(self, e):
        self.prevtext = self.text()
        QLineEdit.focusInEvent(self, e)

    def focusOutEvent(self, e):
        self.setText(self.prevtext)
        QLineEdit.focusOutEvent(self, e)