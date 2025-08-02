from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg 
from matplotlib.figure import Figure
import cv2

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

class HistogramWidget(QWidget):
    thresholdChanged = pyqtSignal(int, int)

    def preInit(self, image, threshold):
        self.channels = 3 if len(image.shape) == 3 else 1
        if threshold != None:
            if self.channels == 3:
                assert self.channels == 3 and len(threshold) == 3
            else:
                assert self.channels == 1 and len(threshold) == 1

        image = image
        self.hists = []
        if self.channels == 3:
            hist1 = cv2.calcHist([image[:, :, 0]], [0], None, [256], [0, 256])
            hist2 = cv2.calcHist([image[:, :, 1]], [0], None, [256], [0, 256])
            hist3 = cv2.calcHist([image[:, :, 2]], [0], None, [256], [0, 256])
            self.hists.append(hist1)
            self.hists.append(hist2)
            self.hists.append(hist3)
        else:
            hist = cv2.calcHist([image], [0], None, [256], [0, 256])
            self.hists.append(hist)
        
        self.thresholds = []
        if threshold != None:
            self.thresholds = threshold
        else:
            if self.channels == 3:
                self.thresholds = [128, 128, 128]
            else:
                self.thresholds = [128]

    def initUI(self):
        
        self.sliders = []
        for i in range(self.channels):
            slider = QSlider(Qt.Orientation.Horizontal)
            slider.setRange(0, 255)
            slider.setSingleStep(1)
            slider.setValue(self.thresholds[i])
            self.sliders.append(slider)

        onlyInt = QIntValidator()
        onlyInt.setBottom(0)

        self.les = []
        for i in range(self.channels):
            le = QLineEdit()
            le.setFixedWidth(30)
            le.setSizePolicy(
                QSizePolicy.Policy.Fixed,
                QSizePolicy.Policy.Expanding
            )
            le.setValidator(onlyInt)
            le.setText(str(self.thresholds[i]))
            self.les.append(le)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.axes = self.canvas.figure.add_subplot(111)
        self.canvas.setMinimumSize(500, 200)
        self.canvas.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        self.hlsliders = []
        for i in range(self.channels):
            hl = QHBoxLayout()
            hl.addWidget(self.sliders[i])
            hl.addWidget(self.les[i])
            hl.setStretch(0, 100)
            hl.setStretch(1, 0)
            hl.setSpacing(0)
            hl.setContentsMargins(QMargins(0, 0, 0, 0))
            self.hlsliders.append(hl)

        self.widsliders = []
        for i in range(self.channels):
            wid = QWidget()
            wid.setLayout(self.hlsliders[i])
            self.widsliders.append(wid)
        
        self.grid = QGridLayout()
        self.grid.addWidget(self.canvas, 0, 0)
        for i in range(self.channels):
            self.grid.addWidget(self.widsliders[i], i + 1, 0)
        
        self.grid.setRowStretch(0, 100)
        self.grid.setHorizontalSpacing(0)
        self.grid.setVerticalSpacing(0)
        self.grid.setContentsMargins(QMargins(0, 0, 0, 0))
        
        self.repaint()

        self.setLayout(self.grid)
        
        for i in range(self.channels):
            self.sliders[i].valueChanged.connect(lambda val, i=i: self.setThreshold(val, i))
            self.les[i].returnPressed.connect(lambda i=i: self.setThreshold(int(self.les[i].text()), i))
    
    def __init__(self, image, *, threshold:list=None):
        super(HistogramWidget, self).__init__()

        self.preInit(image, threshold)
        self.initUI()
    
    def repaint(self):
        self.canvas.axes.clear()
        # self.canvas.axes.axis("off")
        self.canvas.axes.get_xaxis().set_ticks([])
        self.canvas.axes.get_yaxis().set_ticks([])
        self.canvas.axes.patch.set_edgecolor('black')  
        self.canvas.axes.patch.set_linewidth(1)  
        self.canvas.axes.margins(x=0, y=0)
        if self.channels == 3:
            for i in range(self.channels):
                self.canvas.axes.plot(self.hists[i], color=['b', 'g', 'r'][i])
                self.canvas.axes.axvline(x=self.thresholds[i], color=['b', 'g', 'r'][i])
        else:
            self.canvas.axes.plot(self.hists[0])
            self.canvas.axes.axvline(x=self.thresholds[0], color='r')
        self.canvas.draw()

    def setThreshold(self, val, ind):
        assert ind < self.channels
        
        if val < 0: val = 0
        if val > 255: val = 255

        self.sliders[ind].valueChanged.disconnect()
        self.sliders[ind].setValue(val)
        self.sliders[ind].valueChanged.connect(lambda val, i=ind: self.setThreshold(val, i))
        self.les[ind].setText(str(val))
        self.thresholds[ind] = val
        self.repaint()

        self.thresholdChanged.emit(val, ind)

    # def threshold(self) -> list:
    #     return self.thresholds

    # def changeImage(self, image, *, threshold=None):
    #     self.preInit(image, threshold)
    #     self.initUI()

    def mySetEnabled(self, val):
        for i in range(self.channels):
            self.sliders[i].setEnabled(val)
            self.les[i].setEnabled(val)
        
