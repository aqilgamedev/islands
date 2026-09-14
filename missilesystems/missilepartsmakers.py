import missilesystems.rocketproper as rocketproper
from ursina import *

import missilesystems.launchpad as launchpad
from ursina import *
from placeobj import Place
import buildgrid
import missilesystems.rocketsilo as rocketsilo

class StructureAssembly(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "rocketfactory"
        self.nam = "rocketfactory"
        self.item_makes = "casing"
        #print(self.tile.position)
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "topmissile (2).png"
        self.makers = True

    def intializepos(self):
        self.pos =  (self.tile.x,self.tile.y)
        d = [-1,1]
        for p in range(2):
            if p ==0:
                for x in d:
                    self.side.append((self.pos[0]+ x,self.pos[1]))
            elif p ==1:
                for y in d:
                    self.side.append((self.pos[0],self.pos[1]+y))

        #print(self.side)
        self.intial = True


    def update(self):
        if not self.intial:
            self.intializepos()
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if isinstance(silo_hmm,rocketsilo.RocketSilo):
                    self.silo = silo_hmm
                    if not self.item_makes in self.silo.parts:
                        self.silo.parts.append("casing")



class FuelMaker(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "FuelMaker"
        self.nam = "FuelMaker"
        self.item_makes = "fuel"
        self.makers = True
        #print(self.tile.position)
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "fuel.png"

    def intializepos(self):
        self.pos =  (self.tile.x,self.tile.y)
        d = [-1,1]
        for p in range(2):
            if p ==0:
                for x in d:
                    self.side.append((self.pos[0]+ x,self.pos[1]))
            elif p ==1:
                for y in d:
                    self.side.append((self.pos[0],self.pos[1]+y))

        #print(self.side)
        self.intial = True


    def update(self):
        if not self.intial:
            self.intializepos()
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if isinstance(silo_hmm,rocketsilo.RocketSilo):
                    self.silo = silo_hmm
                    if not self.item_makes in self.silo.parts:
                        self.silo.parts.append(self.item_makes)




class Guidance(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "Guidance"
        self.nam = "Guidance"
        self.item_makes = "guidance"
        self.makers = True
        #print(self.tile.position)
        self.pos = 0
        self.side = []
        self.intial = False

    def intializepos(self):
        self.pos =  (self.tile.x,self.tile.y)
        d = [-1,1]
        for p in range(2):
            if p ==0:
                for x in d:
                    self.side.append((self.pos[0]+ x,self.pos[1]))
            elif p ==1:
                for y in d:
                    self.side.append((self.pos[0],self.pos[1]+y))

        #print(self.side)
        self.intial = True


    def update(self):
        if not self.intial:
            self.intializepos()
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if isinstance(silo_hmm,rocketsilo.RocketSilo):
                    self.silo = silo_hmm
                    if not self.item_makes in self.silo.parts:
                        self.silo.parts.append(self.item_makes)










