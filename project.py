from singleton import Singleton

import enum

@Singleton
class Project():

    def __init__(self):
        self.imgpath = None
        self.img = None
        self.metadata = []
        self.history = []

    def isValid(self):
        return self.imgpath != None
    
    def getNumberOfImageChannels(self):
        if self.isValid():
            if len(self.img.shape) == 3:
                return 3
            else:
                return 1

    def reset(self):
        self.imgpath = None
        self.img = None
        self.metadata = []
        self.history = []

if __name__ == "__main__":
    pass