from ursina import *

from placeobj import Place
#pos:the thing



class AutoCrafter(Entity):
    def __init__(self,factory):
        super().__init__()

        self.fac = factory
        self.fac.active = False
        self.parent = self.fac.tile
        self.recipe = factory.recipe
        self.factory = True
        self.nam = self.fac.nam
        self.name = f"a{self.fac.tile.name}"
        self.inputitems = {}
        self.position = self.fac.position
        self.position.z = -4
        self.tile = self.fac.tile
        for i in self.recipe["inp"]:
            self.inputitems[i[0]] = []

        self.unsinp = []
        print(self.inputitems)
        self.maxitem = 10
        self.items = []
        self.max_storage = 10
        self.smeltime = 2
        self.cooking = False
        self.state = "receieve"

        self.indi = Entity(model="quad",parent=self,position=(.25,-.25,-4),color=color.red,scale=.1)

        #recieve processing output


    def deposited(self,inv):
        #print("yea u here",self.state)
        #inv[0] in self.inputitems
        if self.state =="receieve":
            #print("cond1",inv[0])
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

        else:
            return False


    def sortit(self):
        for i in self.unsinp:
            self.inputitems[i].append(i)

        self.unsinp = []

    def update(self):
        if self.state == "processing" and self.cooking != True:
            self.newcook()
        if self.state == "output":
            if self.items == []:
                #print("heyy")
                self.state = "receieve"
                #print(self.state)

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

    def newcook(self):
        # self.tile.enable()
        #print(self.inputitems)
        if self.state == "processing":
            #animation
            self.fac.furnanim["on"].enable()
            self.fac.furnanim["on"].start()

            if self.cancraft(self.recipe) and len(self.items)<=self.maxitem:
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
        for k in range(outp[1]):
            self.items.append(outp[0])
        #print(self.items)
        #inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]



        self.fac.furnanim["on"].finish()
        self.fac.furnanim["on"].disable()
        self.cooking = False
        self.indi.color  = color.red
        self.state = "output"
        #print(self.state)
    def setup(self, pos):
        self.position = pos
