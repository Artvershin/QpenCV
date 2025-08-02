from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from widgets.buttondelegate import ButtonDelegate

from project import Project

class HistoryDialog(QDialog):
    onClose = pyqtSignal()

    def initGUI(self):
        self.setModal(False)
        self.setWindowTitle("History")
        self.resize(150, 300)
        
        self.table = QTableView()

        self.update()

        # delegate = ButtonDelegate()

        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        # self.table.verticalHeader().hide()
        # self.table.setItemDelegate(delegate)
        
        self.grid = QGridLayout()
        self.grid.addWidget(self.table, 0, 0)
        self.setLayout(self.grid)
        
        # self.resize(self.sizeHint())

    def __init__(self):
        super().__init__()
        self.initGUI()

    def update(self):
        self.historyModel = QStandardItemModel()
        self.historyModel.setHorizontalHeaderLabels(["Operation"])

        self.btns = []

        if Project().isValid():
            for i in range(len(Project().history)):
                # item1 = QStandardItem(str(i))
                item2 = QStandardItem(Project().history[i][0])
                # btn = QPushButton("Remove")
                # self.btns.append(btn)
                self.historyModel.appendRow([item2])
        self.table.setModel(self.historyModel)
        
    def closeEvent(self, e):
        self.onClose.emit()
        QDialog.closeEvent(self, e)

        