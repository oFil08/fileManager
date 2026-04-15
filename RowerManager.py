from FileManager import *
from Rower import *

class BikeManager:
    def __init__(self, src:str):
        self.fileManager = FileManager(src)

        lines = self.fileManager.readLines()
        self.bikes = [Rower(*line.split(";")[:-1]) for line in lines]

    def getAvailableBikes(self):
        arr = []

        for bike in self.bikes:
            if(bike.available): arr.append(bike)

        return arr

    def findBike(self, id:str):
        for i, bike in enumerate(self.bikes):
            if(bike.id == id): return i

        return -1;

    def save(self):
        self.fileManager.clearFile()
        
        for bike in self.bikes:
            self.fileManager.writeLine(bike.toFile())



