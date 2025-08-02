import cv2
import numpy as np
import os
import rasterio

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

from dialogs.aboutdialog import AboutDialog
from dialogs.historydialog import HistoryDialog

from dialogs.convolutiondialog import ConvolutionDialog
from dialogs.thresholddialog import ThresholdDialog
from dialogs.colorspacesdialog import ColorSpacesDialog
from dialogs.smoothdialog import SmoothDialog
from dialogs.morphologicaldialog import MorphologicalDialog
from dialogs.edgedetectiondialog import EdgeDetectionDialog
# from dialogs.dialogbase import DialogBase

from project import Project

class MainWindow(QMainWindow):

    def initGUI(self):
        self.setWindowTitle("OpenCV")
        self.resize(800, 600)

        # dial = ConvolutionDialog()
        # dial.exec()

        self.menu_file = QMenu("&File")
        self.action_file_open = QAction("Open")
        self.action_file_saveas = QAction("Save As...")
        self.action_file_close = QAction("Close")
        self.menu_file.addAction(self.action_file_open)
        self.menu_file.addAction(self.action_file_saveas)
        self.menu_file.addAction(self.action_file_close)

        self.menu_edit = QMenu("&Edit")
        self.action_edit_convolution = QAction("Convolution")
        self.action_edit_threshold = QAction("Threshold")
        self.action_edit_colorspaces = QAction("Colorspaces")
        self.action_edit_smoothing = QAction("Smoothing")
        self.action_edit_contours = QAction("Contours")
        self.action_edit_morfological = QAction("Morfological")
        self.action_edit_edgedetection = QAction("Edge Detection")
        self.menu_edit.addAction(self.action_edit_convolution)
        self.menu_edit.addAction(self.action_edit_threshold)
        self.menu_edit.addAction(self.action_edit_colorspaces)
        self.menu_edit.addAction(self.action_edit_smoothing)
        self.menu_edit.addAction(self.action_edit_contours)
        self.menu_edit.addAction(self.action_edit_morfological)
        self.menu_edit.addAction(self.action_edit_edgedetection)

        self.menu_view = QMenu("&View")
        self.action_view_history = QAction("History")
        self.action_view_history.setCheckable(True)
        # self.action_view_history.setChecked(True)
        self.menu_view.addAction(self.action_view_history)

        self.menu_document = QMenu("&Document")
        self.action_document_ptint = QAction("Print")
        self.menu_document.addAction(self.action_document_ptint)

        self.menu_help = QMenu("&Help")
        self.action_help_about = QAction("About")
        self.menu_help.addAction(self.action_help_about)

        self.menuBar().addMenu(self.menu_file)
        self.menuBar().addMenu(self.menu_edit)
        self.menuBar().addMenu(self.menu_view)
        self.menuBar().addMenu(self.menu_document)
        self.menuBar().addMenu(self.menu_help)

        self.image = QLabel()
        self.image.setSizePolicy(
            QSizePolicy.Policy.Ignored,
            QSizePolicy.Policy.Ignored
        )

        self.setCentralWidget(self.image)

        self.action_file_open.triggered.connect(self.openAction)
        self.action_file_saveas.triggered.connect(self.saveAction)
        self.action_file_close.triggered.connect(self.closeAction)

        self.action_edit_convolution.triggered.connect(self.convolutionAction)
        self.action_edit_threshold.triggered.connect(self.thresholdAction)
        self.action_edit_colorspaces.triggered.connect(self.colorspacesAction)
        self.action_edit_smoothing.triggered.connect(self.smoothingAction)
        self.action_edit_contours.triggered.connect(self.contoursAction)
        self.action_edit_morfological.triggered.connect(self.morfologicalAction)
        self.action_edit_edgedetection.triggered.connect(self.edgeDetectionAction)

        self.action_view_history.toggled.connect(self.historyAction)

        self.action_help_about.triggered.connect(self.aboutAction)

    def __init__(self):
        super().__init__()
        self.initGUI()
        self.historydialog = None

    def paintImage(self):
        channels = Project().getNumberOfImageChannels()
        format = QImage.Format.Format_RGB888 if channels == 3 else QImage.Format.Format_Grayscale8
        data = np.array(Project().img[:, :, ::-1]).data if channels == 3 else Project().img.data
        qImg = QImage(data, Project().img.shape[1], Project().img.shape[0], Project().img.shape[1]*1*channels, format)
        pixmap = QPixmap()
        pixmap.convertFromImage(qImg, Qt.ImageConversionFlag.ColorOnly)
        pixmap = pixmap.scaled(self.image.size())
        self.image.setPixmap(pixmap)

    def openAction(self):
        filter = "Images (*.png *.jpg *.jpeg *.tif)"
        dial = QFileDialog()
        dial.setFileMode(QFileDialog.FileMode.ExistingFiles)
        file, _ = dial.getOpenFileName(self, "Open image", "", filter)
        if file:
            if Project().isValid():
                Project().reset()
            img = None
            if file.endswith(".tif"):
                with rasterio.open(file) as f:
                    img = f.read()
                if not (img.shape[0] == 1 or img.shape[0] == 3):
                    mb = QMessageBox.information(self, "Incorrect file", f"The number of channels in the image should be 1 or 3, not {img.shape[0]}")
                    mb.exec()
                    return
                for i in range(img.shape[0]):
                    img[i] = np.interp(img[i], [img[i].min(), img[i].max()], [0, 255])
                img = img.astype(np.uint8)
                img = img.transpose(1, 2, 0)
            else:
                img = cv2.imdecode(np.fromfile(file, dtype=np.uint8), cv2.IMREAD_COLOR)
            Project().imgpath = file
            Project().img = img
            pixmap = QPixmap(Project().imgpath).scaled(self.image.size())
            self.image.setPixmap(pixmap)
            if self.historydialog:
                self.historydialog.update()

    def saveAction(self):
        if Project().isValid():
            dial = QFileDialog()
            path, _ = dial.getSaveFileName()
            if path:
                if not path.endswith(".png"):
                    path += ".png"
                is_success, im_buf_arr = cv2.imencode(os.path.basename(path), Project().img)
                im_buf_arr.tofile(path)
                Project().imgpath = path

    def closeAction(self):
        if Project().isValid():
            Project().reset()
            self.project = None
            self.image.setPixmap(QPixmap())
            if self.historydialog:
                self.historydialog.update()

    def convolutionAction(self):
        if Project().isValid():
            dial = ConvolutionDialog()
            if dial.exec():
                self.paintImage()
                if self.historydialog:
                    self.historydialog.update()
    
    def thresholdAction(self):
        if Project().isValid():
            dial = ThresholdDialog()
            if dial.exec():
                self.paintImage()
                if self.historydialog:
                    self.historydialog.update()

    def colorspacesAction(self):
        if Project().isValid():
            if Project().getNumberOfImageChannels() != 1:
                dial = ColorSpacesDialog()
                if dial.exec():
                    self.paintImage()
                    if self.historydialog:
                        self.historydialog.update()

    def smoothingAction(self):
        if Project().isValid():
            dial = SmoothDialog()
            if dial.exec():
                self.paintImage()
                if self.historydialog:
                    self.historydialog.update()

    def contoursAction(self):
        pass

    def morfologicalAction(self):
        if Project().isValid():
            dial = MorphologicalDialog()
            if dial.exec():
                self.paintImage()
                if self.historydialog:
                    self.historydialog.update()

    def edgeDetectionAction(self):
        if Project().isValid():
            dial = EdgeDetectionDialog()
            if dial.exec():
                self.paintImage()
                if self.historydialog:
                    self.historydialog.update()

    def historyAction(self, val):
        if val:
            if self.historydialog == None:
                self.historydialog = HistoryDialog()
                self.historydialog.onClose.connect(lambda: self.action_view_history.setChecked(False))
                self.historydialog.move(self.x() + self.width() + 10, self.y())
                self.historydialog.show()
        else:
            self.historydialog.close()
            self.historydialog = None

    def aboutAction(self):
        dial = AboutDialog()
        dial.exec()

    def resizeEvent(self, e):
        if Project().isValid():
            self.paintImage()
        QMainWindow.resizeEvent(self, e)

    def closeEvent(self, e):
        # if self.historydialog:
        #     self.historydialog.close()
        QApplication.exit()
        QMainWindow.closeEvent(self, e)

if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()