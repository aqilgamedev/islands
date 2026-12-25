import missilesystems.rocketproper as rocketproper
from ursina import *

import missilesystems.launchpad as launchpad
from ursina import *
from placeobj import Place
import buildgrid
import missilesystems.rocketsilo as rocketsilo



class Alloyfurnace(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "alloyfurance"
        self.nam = "alloyfurance"
        self.item_makes = "casing"

        #print(self.tile.position)

        self.recipe = {
            "inp": [["titanium ingot", 20],
                    ["cast iron", 10]],
            "outp": [self.item_makes, 1]
        }

        self.product = []
        self.state = "receieve"
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "alloy furnace static.png"
        self.allouanim = {
            "idle": self.tile,
            "on": Animation("alloy_anim_", autoplay=False, loop=True, scale=1, parent=self.tile,
                            z=-4),
        }

        self.allouanim["on"].disable()
        self.allouanim["idle"].enable()

        self.maxitem = 40

        self.cooking = False
        self.makers = True
        self.inputitems = {}

        self.indi = Entity(model="quad",parent=self.tile,position=(.25,-.25,-4),color=color.red,scale=.1)
        self.unsinp = []
        self.smeltime = 5


        for i in self.recipe["inp"]:
            self.inputitems[i[0]] = []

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



    def checker(self):
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if isinstance(silo_hmm,rocketsilo.RocketSilo):
                    self.silo = silo_hmm
                    if not self.item_makes in self.silo.parts:
                        self.silo.parts.append("casing")
                        self.product = []

    def update(self):
        if not self.intial:
            self.intializepos()

        if self.product != []:
            self.checker()

        if self.state == "processing" and self.cooking != True:
            self.newcook()
        if self.state == "output":
            if self.product == []:
                #print("heyy")
                self.state = "receieve"



    def newcook(self):
        # self.tile.enable()
        #print(self.inputitems)
        if self.state == "processing":
            #animation
            self.allouanim["on"].enable()
            self.allouanim["on"].start()

            if self.cancraft(self.recipe) and self.product == []:
                #print(2)
                self.cooking = True
                for i in self.recipe["inp"]:
                    for k in range(i[1]):

                        if self.inputitems[i[0]] != []:
                            self.inputitems[i[0]].pop()

                #print(self.inputitems)
                #print(self.furnanim["on"].position)
                self.indi.color = color.green
                invoke(self.cook, delay=self.smeltime)

    def cook(self):
        outp = self.recipe["outp"]
        self.product = outp

        #print(self.items)
        #inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]

        self.allouanim["on"].finish()
        self.allouanim["on"].disable()
        self.cooking = False
        self.indi.color  = color.red
        self.state = "output"

    def cancraft(self,rec):
        ready = False
        for x in rec["inp"]:
            if len(self.inputitems[x[0]]) >= x[1]:
                #print(len(self.inputitems[x[0]]) >= x[1])
                ready=True
            else:
                ready = False
                break

        return ready

    def sortit(self):
        for i in self.unsinp:
            self.inputitems[i].append(i)

        self.unsinp = []

    def deposited(self,inv):
        #print("yea u here",self.state)
        #inv[0] in self.inputitems
        #print("alloy dep")
        if self.state =="receieve":
            #print("cond1",inv[0])
            if not inv in self.inputitems.keys():
                return
            if  len(self.inputitems[inv]) <= self.maxitem:
                #print("??",self.inputitems[inv])
                self.indi.color = color.yellow
                # print(len(inv) + len(self.items) <= self.maxitem)
                self.unsinp.append(inv)
                self.sortit()
                if self.cancraft(self.recipe):
                    self.state = "processing"
                    self.indi.color = color.green
                #print(self.inputitems)
                #self.inputitems[inv[0]].extend(inv)
                # print(inv)





class Warhaead(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "Guidance"
        self.nam = "Guidance"
        self.item_makes = "warhead"
        self.makers = True
        #print(self.tile.position)
        self.pos = 0
        self.side = []
        self.intial = False


        self.recipe = {
            "inp": [["coal", 20],
                    ["stone",10],
                    ["cast iron", 10]],
            "outp": [self.item_makes, 1]
        }

        self.product = []
        self.state = "receieve"
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "alloy furnace static.png"
        self.waranim = {
            "idle": self.tile,
            "on": Animation("alloy_anim_", autoplay=False, loop=True, scale=1, parent=self.tile,
                            z=-4),
        }

        self.waranim["on"].disable()
        self.waranim["idle"].enable()

        self.maxitem = 40

        self.cooking = False
        self.makers = True
        self.inputitems = {}

        self.indi = Entity(model="quad",parent=self.tile,position=(.25,-.25,-4),color=color.red,scale=.1)
        self.unsinp = []
        self.smeltime = 5


        for i in self.recipe["inp"]:
            self.inputitems[i[0]] = []

    def newcook(self):
        # self.tile.enable()
        #print(self.inputitems)
        if self.state == "processing":
            #animation
            self.waranim["on"].enable()
            self.waranim["on"].start()

            if self.cancraft(self.recipe) and self.product == []:
                #print(2)
                self.cooking = True
                for i in self.recipe["inp"]:
                    for k in range(i[1]):

                        if self.inputitems[i[0]] != []:
                            self.inputitems[i[0]].pop()

                #print(self.inputitems)
                #print(self.furnanim["on"].position)
                self.indi.color = color.green
                invoke(self.cook, delay=self.smeltime)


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

    def cook(self):
        outp = self.recipe["outp"]
        self.product = outp

        # print(self.items)
        # inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]

        self.waranim["on"].finish()
        self.waranim["on"].disable()
        self.cooking = False
        self.indi.color = color.red
        self.state = "output"

    def cancraft(self, rec):
        ready = False
        for x in rec["inp"]:
            if len(self.inputitems[x[0]]) >= x[1]:
                    # print(len(self.inputitems[x[0]]) >= x[1])
                ready = True
            else:
                ready = False
                break

        return ready

    def sortit(self):
        for i in self.unsinp:
            self.inputitems[i].append(i)

        self.unsinp = []

    def deposited(self, inv):
        # print("yea u here",self.state)
        # inv[0] in self.inputitems
        # print("alloy dep")
        if self.state == "receieve":
            # print("cond1",inv[0])
            if not inv in self.inputitems.keys():
                return
            if len(self.inputitems[inv]) <= self.maxitem:
                # print("??",self.inputitems[inv])
                self.indi.color = color.yellow
                # print(len(inv) + len(self.items) <= self.maxitem)
                self.unsinp.append(inv)
                self.sortit()
                if self.cancraft(self.recipe):
                    self.state = "processing"
                    self.indi.color = color.green
                # print(self.inputitems)
                # self.inputitems[inv[0]].extend(inv)
                # print(inv)



    def checker(self):
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm = buildgrid.PLACED[p]
                # print(silo_hmm.name)
                if isinstance(silo_hmm, rocketsilo.RocketSilo):
                    self.silo = silo_hmm
                    if not self.item_makes in self.silo.parts:
                        self.silo.parts.append(self.item_makes)
                        self.product = []
    def update(self):
        if not self.intial:
            self.intializepos()

        if self.product != []:
            self.checker()

        if self.state == "processing" and self.cooking != True:
            self.newcook()
        if self.state == "output":
            if self.product == []:
                #print("heyy")
                self.state = "receieve"




class FuelMaker(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "electrolyser"
        self.nam = "electrolyser"
        self.item_makes = "fuel"
        self.makers = True
        #print(self.tile.position)
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.orgin = .5, .5
        #self.tile.position = (self.tile.position.x,self.tile.position.y,-3)
        self.tile.texture = "electrolyser.png"
        self.tile.scale = (2.5,2)
        self.parent = self.tile
        self.tile.powergen = True
        self.tile.pactive = True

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
        if self.tile.pactive:

            for p in self.side:
                pg = buildgrid.Storeplace()
                if not pg.checkiffree(p):
                    silo_hmm =  buildgrid.PLACED[p]
                    #print(silo_hmm.name)
                    if isinstance(silo_hmm,rocketsilo.RocketSilo):
                        self.silo = silo_hmm
                        if not self.item_makes in self.silo.parts:
                            self.silo.parts.append(self.item_makes)







