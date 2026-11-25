from  creategrid import GridMaker
from buildgrid import Storeplace
from ursina import *
import random




class Placestuff:
    def __init__(self,obj,amounttoplace,gridmaker):
        self.obj = obj
        self.grid = gridmaker
        self.placementgrid = Storeplace()
        self.gridbict = self.grid.gridpos
        self.amounttoplace = amounttoplace

    def place(self):
        paceableland = []
        for obj in self.gridbict:
            if(self.gridbict[obj].layer == "land"):
                paceableland.append(obj)
            #print(self.gridbict[obj].layer)
        #print(len(paceableland))
        placed = 0
        while placed <= self.amounttoplace:
            tile = random.choice(paceableland)
            if self.placementgrid.checkiffree(tile):
                o = self.obj()
                o.tile.position = tile[0],tile[1],-3
                self.placementgrid.add(tile,o)
                paceableland.remove(tile)
                placed += 1



