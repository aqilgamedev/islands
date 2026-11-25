from ursina import *
import inventory  as inv
import buildgrid
from placeobj import Place


class Bulletrounds(Place):
    def __init__(self):
        super().__init__()
        self.tile.name = "bulletrounds"
        self.nam = "bulletrounds"
        self.item_makes = "bullets"

        #print(self.tile.position)

        self.recipe = {
            "inp": [["coal", 5],
                    ["iron", 1]],
            "outp": [self.item_makes, 5]
        }

        self.product = []
        self.state = "receieve"
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "images/ammomakerfiles/bulletmaker.png"


        self.maxitem = 40

        self.cooking = False
        self.makers = True
        self.inputitems = {}

        self.indi = Entity(model="quad",parent=self.tile,position=(.25,-.25,-4),color=color.red,scale=.1)
        self.unsinp = []
        self.smeltime = 2
        self.builg = buildgrid.hoverch()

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
        """
             self.silo = silo_hmm
                            if not self.item_makes in self.silo.parts:
                                self.silo.parts.append("casing")
                                self.product = []
                                """
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if hasattr(silo_hmm,"gunta"):
                    #print_info(self.product,'no issue here')
                    self.gun = silo_hmm
                    if len(self.gun.gunta)<= self.gun.ammostore:
                        self.gun.gunta.extend(self.product)
                        print_warning("do something")
                        self.product = []

    def specialcook(self):
        check = False

        for x in self.recipe["inp"]:
            if inv.ITEMS[x[0]] - x[1] >= 0:
                check =  True
            else:
                check =  False
                return False

        if not self.cooking and check:
            for i in self.recipe["inp"]:
                inv.ITEMS[i[0]] = inv.ITEMS[i[0]] - i[1]

            self.indi.color = color.green
            invoke(self.cook, delay=self.smeltime)



    def update(self):
        if not self.intial:
            self.intializepos()

        if self.product != []:
            self.checker()



        else:
            hoverd = self.builg.hovered2(self)
            if hoverd:
                if held_keys["left mouse"]:
                    self.specialcook()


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
            #no animation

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
        for i in range(outp[1]):
            self.product.append(outp[0])

        #print(self.items)
        #inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]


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



class Cannonrounds(Place):
    def __init__(self):
        super().__init__()
        self.gun = None
        self.tile.name = "cannonrounds"
        self.nam = "cannonrounds"
        self.item_makes = "cannonr"

        #print(self.tile.position)

        self.recipe = {
            "inp": [["coal", 10],
                    ["iron", 2]],
            "outp": [self.item_makes, 5]
        }

        self.product = []
        self.state = "receieve"
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "images/ammomakerfiles/cannonround.png"


        self.maxitem = 40

        self.cooking = False
        self.makers = True
        self.inputitems = {}

        self.indi = Entity(model="quad",parent=self.tile,position=(.25,-.25,-4),color=color.red,scale=.1)
        self.unsinp = []
        self.smeltime = 2
        self.builg = buildgrid.hoverch()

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
        """
             self.silo = silo_hmm
                            if not self.item_makes in self.silo.parts:
                                self.silo.parts.append("casing")
                                self.product = []
                                """
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if hasattr(silo_hmm,"canta"):
                    #print_info(self.product,'no issue here')
                    self.gun = silo_hmm
                    if len(self.gun.canta) <= self.gun.ammostore:
                        self.gun.canta.extend(self.product)
                        print_warning("do something")
                        self.product = []

    def specialcook(self):
        check = False

        for x in self.recipe["inp"]:
            if inv.ITEMS[x[0]] - x[1] >= 0:
                check =  True
            else:
                check =  False

        if not self.cooking and check:
            for i in self.recipe["inp"]:
                inv.ITEMS[i[0]] = inv.ITEMS[i[0]] - i[1]

            self.indi.color = color.green
            invoke(self.cook, delay=self.smeltime)



    def update(self):
        if not self.intial:
            self.intializepos()

        if self.product != []:
            self.checker()



        else:
            hoverd = self.builg.hovered2(self)
            if hoverd:
                if held_keys["left mouse"]:
                    self.specialcook()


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
            #no animation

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
        for i in range(outp[1]):
            self.product.append(outp[0])

        #print(self.items)
        #inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]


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


