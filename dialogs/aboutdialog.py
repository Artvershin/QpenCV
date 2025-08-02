from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

class AboutDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setModal(True)
        self.setWindowTitle("About")
        self.resize(300, 200)

        self.lab = QLabel("Made by Avershin Artem")
        self.lay = QGridLayout()
        self.lay.addWidget(self.lab, 0, 0)
        self.setLayout(self.lay)