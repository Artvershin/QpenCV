import cv2
import numpy as np
import math

from PyQt6.QtCore import *
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtMultimedia import *

class ImageView(QLabel):

    def __init__(self, img=None):
        super().__init__()
        self.factor = 0.5 + 0.5*5**0.5  # golden ratio
        self.currentImage = img
        self.zoom = 1
        self.curX = None
        self.curY = None
        if not self.currentImage is None:
            self.curX, self.curY = 0, 0
            # self.curHeight, self.curWidth = self.currentImage.shape[:-1]
            self.__drawImage()

    def setImage(self, img):
        self.image = img
        self.currentImage = img
        self.curX, self.curY = 0, 0
        self.__drawImage()

    def __drawImage(self):
        channels = 3 if len(self.currentImage.shape) == 3 else 1
        format = QImage.Format.Format_RGB888 if channels == 3 else QImage.Format.Format_Grayscale8

        img = None
        if self.zoom == 1:
            img = self.currentImage
        else:
            # k = math.e**self.zoom
            # w = self.currentImage.shape[1] / k
            # h = self.currentImage.shape[0] / k
            # x = self.curX + w/2
            # y = self.curY + h/2
            # mat = cv2.getRotationMatrix2D((x, y), 0, k)
            # img = cv2.warpAffine(self.currentImage, mat, self.currentImage.shape[1::-1], flags=cv2.INTER_LINEAR)

            k = self.factor**(self.zoom - 1)
            # New size
            nw = round(self.currentImage.shape[1] / k)
            nh = round(self.currentImage.shape[0] / k)
            # Borders
            if channels == 3:
                img = np.zeros([nh, nw, 3], dtype=self.currentImage.dtype)
            else:
                img = np.zeros([nh, nw], dtype=self.currentImage.dtype)
            x1 = self.curX
            y1 = self.curY
            x2 = x1 + nw
            y2 = y1 + nh
            dx1, dx2 = 0, 0
            dy1, dy2 = 0, 0
            if x1 < 0: 
                dx1 = -x1
            elif x2 > self.currentImage.shape[1]:
                dx2 = x2 - self.currentImage.shape[1]
            if y1 < 0:
                dy1 = -y1
            elif y2 > self.currentImage.shape[0]:
                dy2 = y2 - self.currentImage.shape[0]
            # Cropped image
            if ((y2 - dy2) - (dy1 + y1)) > 1 and ((x2 - dx2) - (dx1 + x1)) > 1:
                img[dy1:(nh - dy2), dx1:(nw - dx2)] = self.currentImage[(dy1 + y1):(y2 - dy2), (dx1 + x1):(x2 - dx2)]
            
        data = np.array(img[:, :, ::-1]).data if channels == 3 else img.data
        qImg = QImage(data, img.shape[1], img.shape[0], img.shape[1]*1*channels, format)
        pixmap = QPixmap()
        pixmap.convertFromImage(qImg, Qt.ImageConversionFlag.ColorOnly)
        pixmap = pixmap.scaled(self.size())
        self.setPixmap(pixmap)

    def resizeEvent(self, e):
        self.__drawImage()
        QLabel.resizeEvent(self, e)

    def mousePressEvent(self, e):
        QLabel.mousePressEvent(self, e)

    def mouseMoveEvent(self, e):
        QLabel.mouseMoveEvent(self, e)
    
    def mouseReleaseEvent(self, e):
        QLabel.mouseReleaseEvent(self, e)

    def wheelEvent(self, e):
        pos = e.position()
        x = round(pos.x())
        y = round(pos.y())
        if x < self.size().width() and y < self.size().height():
            if e.angleDelta().y() > 0:
                self.zoom += 1
            else:
                self.zoom -= 1
            if self.zoom > 1:
                if e.angleDelta().y() > 0:
                    k_prev = self.factor**(self.zoom - 2)
                    k = self.factor**(self.zoom - 1)
                    # Relative coords
                    rx = x / self.size().width()
                    ry = y / self.size().height()
                    # Prev size
                    pw = self.currentImage.shape[1] / k_prev
                    ph = self.currentImage.shape[0] / k_prev
                    # Global coords
                    gx = rx * pw + self.curX
                    gy = ry * ph + self.curY
                    # New size
                    nw = round(self.currentImage.shape[1] / k)
                    nh = round(self.currentImage.shape[0] / k)
                    # Borders
                    x1 = int(gx - nw/2)
                    y1 = int(gy - nh/2)
                    x2 = x1 + round(nw)
                    y2 = y1 + round(nh)
                    # if x1 < 0: x1 -= x1
                    # elif x2 > self.currentImage.shape[1]: x1 -= x2 - self.currentImage.shape[1]
                    # if y1 < 0: y1 -= y1
                    # elif y2 > self.currentImage.shape[0]: y1 -= y2 - self.currentImage.shape[0]
                    # x2 = x1 + round(nw)
                    # y2 = y1 + round(nh)

                    self.curX = x1
                    self.curY = y1

                    print(self.currentImage.shape)

                    print(self.currentImage.shape[1], self.currentImage.shape[0], pw, ph, nw, nh, 
                          rx, ry, self.zoom, self.curX, x2, self.curY, y2)
                else:
                    pass


                # k = math.e**self.zoom
                # w = self.currentImage.shape[1] / k
                # h = self.currentImage.shape[0] / k
                # k2 = math.e**(zoom_prev)
                # w2 = self.currentImage.shape[1] / k2
                # h2 = self.currentImage.shape[0] / k2
                # difW = (w2 - w) / 2
                # difH = (h2 - h) / 2
                # relX = x / self.size().width()
                # relY = y / self.size().width()

                # # cv2.resize(img, (width2, height2), interpolation = alg[1])

                # self.curX += difW
                # self.curY += difH
                # self.curX += (relX - 0.5)*w
                # self.curY += (relY - 0.5)*h
                # if self.curX < 0: self.curX = 0
                # elif self.curX > self.currentImage.shape[1] - w: self.curX = self.currentImage.shape[1] - w
                # if self.curY < 0: self.curY = 0
                # elif self.curY > self.currentImage.shape[0] - h: self.curY = self.currentImage.shape[0] - h

                # imx = w
                # imx *= x / self.size().width()
                # imx = round(imx)
                # imy = h
                # imy *= y / self.size().height()
                # imy = round(imy)
                # if e.angleDelta().y() < 0:
                #     k2 = math.e**(self.zoom + 1)
                #     w2 = self.currentImage.shape[1] / k2
                #     h2 = self.currentImage.shape[0] / k2
                #     difW = (w - w2) / 2
                #     difH = (h - h2) / 2
                #     self.curX -= difW
                #     self.curY -= difH
                #     if self.curX < 0: self.curX = 0
                #     if self.curY < 0: self.curY = 0
                # else:
                #     self.curX += w/2 - imx
                #     self.curY += h/2 - imy
                #     if self.curX > self.currentImage.shape[1] - w: self.curX = self.currentImage.shape[1] - w
                #     if self.curY > self.currentImage.shape[0] - h: self.curY = self.currentImage.shape[0] - h
            
                
                self.__drawImage()
            elif self.zoom == 1:
                self.curX = 0
                self.curY = 0
                self.__drawImage()
            else:
                self.zoom = 1
        QLabel.wheelEvent(self, e)