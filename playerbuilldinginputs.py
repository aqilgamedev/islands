from ursina import *
from buildgrid import Storeplace
from buildremoveselect import Buildingsustem

class Seeinputs(Entity):
    def __init__(self,grid):
        self.states = ["build","select","remove"]
        self.currentstate = self.states[1]
        self.grid = grid.gridpos
        self.tile = Storeplace()
        self.buid = Buildingsustem()
        self.itemtobuild = ""
        self.config = False
        super().__init__()

    def update(self):

        if held_keys["o"]:
            self.currentstate = self.states[1]

        if self.currentstate == self.states[0]:
            mousecords = mouse.world_point

            mx = int(mousecords.x)
            my = int(mousecords.y)

            gridpos = (mx, my)
            if mx < 0 or my < 0:
                pass
            else:
                if(held_keys['left mouse']and self.currentstate == self.states[0]):
                    if(self.grid[gridpos].layer == "land"):
                        if(self.tile.checkiffree(gridpos)):
                            #print(mousecords)
                            self.buid.build(gridpos,self.itemtobuild)

            mousecords = mouse.world_point

            mx = int(mousecords.x)
            my = int(mousecords.y)
            gridpos = (mx, my)
            if mx < 0 or my < 0:
                pass
            else:
                if(held_keys["right mouse"] and not self.config):
                    if(self.tile.checkiffree(gridpos) != True):
                        self.buid.remove(gridpos)








    def setbuildstate(self,item):
        self.currentstate = self.states[0]
        self.itemtobuild = item




