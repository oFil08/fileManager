import os
import re

class FileManager:
    def __init__(self, src:str, clear:bool=False):
        if(not re.search("^[a-zA-Z][^.]*(.txt)$", src)): raise NameError("illegal file name!")
        self.src = src

        if not os.path.exists(src): open(src, "x")

        if clear: self.clearFile()

    def writeLine(self, line, clear:bool=False):
        if clear: self.clearFile()
        open(self.src, "a").write(line+"\n")

    def readLines(self):
        with open(self.src, "r") as f:
            return [line.strip() for line in f if line.strip()]
    
    def clearFile(self):
        open(self.src, "w").write("")
    

