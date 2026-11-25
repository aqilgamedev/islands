from ursina import *
import buildgrid
import random
from alltile.stone import Stone, Coal, Iron, Raw_Titanium

Nodes = {}
#pos:type
coal =  [Texture("veins/stone/stonevein (7).png"),Texture("veins/stone/stonevein (5).png")]
iron = [Texture("veins/iron/ironvein (3).png"),Texture("veins/iron/ironvein (5).png")]
stone = [Texture("veins/coal/coalvein (7).png"),Texture("veins/coal/coalvein (6).png")]
raw_titanium = [Texture("veins/titanium/titanium_0.png"),Texture("veins/titanium/titanium_3.png")]
nodetexture ={
    "coal":coal,
    "iron":iron,
    "stone":stone,
    "raw titanium":raw_titanium,
}
r = ["stone","coal","iron","raw titanium"]
xy = [-1,0,1]
class ResourceNode:
    def __init__(self):
        self.possibleveinloc = {}
        self.slots = []
        self.veinsperstone = 2
        for i in r:
            for k in range(self.veinsperstone):
                self.slots.append(i)



    def getpatches(self):
        for i,j in buildgrid.PLACED.items():

            if j.nam in r:
                #Entity(model="quad",position=i,z=-2)
                #print("yep")
                self.possibleveinloc[i] = j.nam

    def checkfree(self,pos):
        l = self.possibleveinloc.keys()
        nl = Nodes.keys()
        if pos in l:
            return False
        elif pos in nl:
            return False
        else:
            return True
    def loadvein(self,data):
        global Nodes
        Nodes = data
        for p,r in Nodes.items():
            Entity(model="quad", position=p, z=-2, texture=random.choice(nodetexture[r]))


    def makevein(self):
        for i,j in self.possibleveinloc.items():
            x,y = i
            if j in self.slots:
                self.slots.remove(j)

                if random.randint(1,2) == 1:
                    for k in [-1,1]:
                        p = (x+k,y+k)
                        if self.checkfree(p):
                            Entity(model="quad", position=p, z=-2,texture=random.choice(nodetexture[j]))
                            Nodes[p] = j
                else:
                    for k in [-1,1]:
                        p = (x-k,y+k)
                        if self.checkfree(p):
                            Entity(model="quad", position=p, z=-2,texture=random.choice(nodetexture[j]))
                            Nodes[p] = j

                for k in [-1,1]:
                    p = (x,y+k)
                    if self.checkfree(p):
                        Entity(model="quad", position=p, z=-2,texture=random.choice(nodetexture[j]))
                        Nodes[p] = j
                    p = (x+k, y)
                    if self.checkfree(p):
                        Entity(model="quad", position=p, z=-2,texture=random.choice(nodetexture[j]))
                        Nodes[p] = j





