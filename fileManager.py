import os
import re

class FileManager:
    def __init__(self, src:str, clear:bool=False):
        if(not re.search("^[a-zA-Z][^.]*(.txt)$", src)): raise NameError("illegal file name!")

        if not os.path.exists(src): open(src, "x")

        if clear: open(src, "w").write("")

        self.src = src
        self.fileWrite = open(src, "a")
        self.fileRead = open(src, "r")
        self.lines = [line for line in self.fileRead]

    def writeLine(self, line):
        self.fileWrite.write(line+"\n")
        self.lines.append(line)

    def readLines(self):
        return self.lines
    
    def readLine(self, index):
        return self.lines[index]
    


