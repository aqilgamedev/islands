from ursina import *
import tileobject
import ondestroydrop
from craft.tablecrafting import CraftingUi
from placeobj import Place
import buildgrid

class WorkBench(Place):
    def __init__(self):
        super().__init__()
        self.crafting = CraftingUi()
        #self.tile.scale = (1,0.5,0.1)
        self.tile.collider = "box"
        self.tile.name = "bench"
        self.tile.texture = Texture("images/craftbench.png")
        self.nam = "bench"
        self.natural = False
        self.crafting.closeui()
        self.builg = buildgrid.hoverch()
        #self.whendest = ondestroydrop.Spawnitems(2,"gem",self)
        #self.tile.add_script(self.whendest)

    def update(self):
        hoverd = self.builg.hovered2(self)
        if hoverd:
            #print("hovered me")
            if held_keys["left mouse"]:
                self.crafting.openui()

        if held_keys["e"]:
            self.crafting.closeui()



