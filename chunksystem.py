from ursina import *

import creategrid
from creategrid import GridMaker

Chunks = {}

class Breakintochunks:
    def __init__(self, creategrid):
        self.gridbase = creategrid
        self.tilelenght = 10
        self.currentcords = 0


    def Createchunks(self):
        size = 50

        keys = []
        for x in range(0,(size)//(self.tilelenght)):
            for y in range(0,(size)//(self.tilelenght)):
                keys.append((y,x))
        #print(keys)
        prevx = 0
        prevy =0
        for x in range(0,len(keys)):
            tile = []
            xi,yi = keys[x]
            lastx = (self.tilelenght*xi)+1
            lasty = (self.tilelenght*yi)+1

            firstx = lastx-1
            firsty = lasty -1

            for i in range(firsty,lasty+self.tilelenght-1):
                for j in range(firstx,lastx++self.tilelenght-1):
                    tile.append((j,i))
            #print(tile)

            if(x >0):
                Chunks[keys[x]] = tile


        #for u in Chunks:
           # print(Chunks[u])

    def checkifinsamechunks(self,pos):
        x = pos[0] // self.tilelenght
        y = pos[1] // self.tilelenght
        current_tile = (x, y)
        if(self.currentcords == current_tile):
            return True
        else:
            return False



    def loadchunks(self,pos):
        x = pos[0]//self.tilelenght
        y = pos[1] // self.tilelenght
        current_tile = (x,y)
        self.currentcords = current_tile
        #print(current_tile)
        chunk =  [current_tile]
        if (current_tile[0]+1,current_tile[1]) in Chunks:
            leftchunk = current_tile[0]+1,current_tile[1]
            chunk.append(leftchunk)
        if (current_tile[0]-1,current_tile[1]) in Chunks:
            rightchunk = current_tile[0]-1,current_tile[1]
            chunk.append(rightchunk)
        if (current_tile[0],current_tile[1]+1) in Chunks:
            upchunk = current_tile[0],current_tile[1]+1
            chunk.append(upchunk)
        if (current_tile[0], current_tile[1] - 1) in Chunks:
            downchunk = current_tile[0], current_tile[1] - 1
            chunk.append(downchunk)



        #conrners
        if (current_tile[0]+1,current_tile[1]+1) in Chunks:
            urcorner = current_tile[0]+1,current_tile[1]+1
            chunk.append(urcorner)
        if (current_tile[0]-1,current_tile[1]+1) in Chunks:
            ULcorner = current_tile[0]-1,current_tile[1]+1
            chunk.append(ULcorner)
        if (current_tile[0]+1,current_tile[1]-1) in Chunks:
            DRcorner = current_tile[0]+1,current_tile[1]-1
            chunk.append(DRcorner)
        if (current_tile[0]-1, current_tile[1] - 1) in Chunks:
            LDcorner = current_tile[0]-1, current_tile[1] - 1
            chunk.append(LDcorner)

        #for k in Chunks:
          #  print(Chunks[k])
        #print(len(self.gridbase.gridpos))
        #print()
        #print(self.gridbase.gridpos.keys())
        for c in chunk:
            pos = (int(c[0]), int(c[1]))
            tiles = Chunks[pos]
            for ti in tiles:
                pos = (int(ti[0]),int(ti[1]))
                self.gridbase.gridpos[pos].tile.enable()

    def offalchunks(self):
        for t in self.gridbase.gridpos:self.gridbase.gridpos[t].tile.disable()










