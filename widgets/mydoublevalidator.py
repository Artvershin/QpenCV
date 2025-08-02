from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

class MyDoubleValidator(QDoubleValidator):
        
    def __init__(self, bottom, top, decimals):
        super().__init__(bottom, top, decimals)
        loc = QLocale(QLocale.Language.C)
        loc.setNumberOptions(QLocale.NumberOption.RejectGroupSeparator)
        self.setLocale(loc)
        self.setNotation(QDoubleValidator.Notation.StandardNotation)