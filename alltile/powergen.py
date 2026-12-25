from ursina import *

import buildgrid
from placeobj import Place
import inventory  as inv

class Steamgen(Place):
    def __init__(self):
        super().__init__()

        self.nam = "steamgen"
        self.tile.name = "steamgen"

        self.resneed = "coal"

        self.product = []
        self.state = "receieve"
        self.pos = 0
        self.side = []
        self.intial = False
        self.tile.texture = "images/steamgen.png"
        #time it taks one coal to be used up
        self.activetime = 8

        self.maxitem = 2

        self.cooking = False
        self.makers = True
        self.inputitems = []
        self.blocksinrange = []
        self.genactive = False

        self.builg = buildgrid.hoverch()

        self.indi = Entity(model="quad", parent=self.tile, position=(.25, -.25, -4), color=color.red, scale=.1)

        self.solid = Entity(parent=self.tile, z=-3, name="not a part",
                            color=color.white, scale=1)
        self.sphere = Entity(model=Circle(30, radius=4.5, thickness=10),
                             color=color.white10, parent=self.tile, z=-2)
        self.solid.collider = SphereCollider(self.solid, radius=5.5)

        self.last_target_check = 0
        self.target_check_interval = 1

    def intializepos(self):
        self.pos = (self.tile.x, self.tile.y)
        d = [-1, 1]
        for p in range(2):
            if p == 0:
                for x in d:
                    self.side.append((self.pos[0] + x, self.pos[1]))
            elif p == 1:
                for y in d:
                    self.side.append((self.pos[0], self.pos[1] + y))

        # print(self.side)
        self.intial = True


    def checker(self):
        hit = self.solid.intersects(ignore=[self.tile,self.solid, self.sphere])
        if hit.hit:
            # print(hit.entities)
            for e in hit.entities:
                if e.name == "electrolyser":
                    print(e.name,"help the elctrolyuser")
                if hasattr(e,"powergen"):
                    #print("a user of power")
                    if e.powergen:
                        if not e in self.blocksinrange:
                           # print("a user of power")
                            self.blocksinrange.append(e)
                            #print(e.name,"see is there is elcetrolyser")
                # print(silo_hmm.name)
        #self.state = "using"

    def poweroff(self):

        if self.inputitems == []:
            self.genactive = False
            self.indi.color = color.red
            self.state = "receieve"
            for i in self.blocksinrange:
                i.pactive = False
        else:
           # print(self.inputitems)
            #print(self.inputitems)
            #self.inputitems.pop()
            #print("pls work")
            self.poweron()


    def poweron(self):
        self.genactive = True
        self.inputitems.pop()
        for i in self.blocksinrange:
            i.pactive = True
        self.indi.color = color.green
        invoke(self.poweroff,delay=self.activetime)

    def specialcook(self):
        check = False
        if inv.ITEMS[self.resneed] -1 >= 0:
            check = True
            inv.ITEMS[self.resneed] -= 1
            self.inputitems.append(self.resneed)
            # self.genactive = True
            # true funcs start
            self.indi.color = color.green
            self.state = "using"



            #print("maual activation")


    def update(self):
        #if not self.intial:
         #   self.intializepos()
         #   self.intial = True

        current_time = time.time()
        if current_time - self.last_target_check >= self.target_check_interval:
            self.checker()
            self.last_target_check = current_time



        if self.state == "receieve":
            hoverd = self.builg.hovered2(self)
            if hoverd:
                #print("hovered powereee")
                #print_warning(self.blocksinrange)
                if held_keys["left mouse"]:
                    self.specialcook()

        #show sphere are not
        if not mouse.is_outside:
            mousex = int(mouse.world_point.x)
            mousey = int(mouse.world_point.y)


            if (mousex,mousey) == (self.tile.x,self.tile.y):

                self.sphere.enable()
                #print("howv")
            else:
                self.sphere.disable()



        if self.state == "using" and not self.genactive:
            self.poweron()
            #print("started makeing power")



    def deposited(self, inv):
        # print("yea u here",self.state)
        # inv[0] in self.inputitems
        # print("alloy dep")
        if self.state ==  "receieve":

            # print("cond1",inv[0])
            if  inv != self.resneed:
                return
            elif len(self.inputitems) <= self.maxitem:
                # print("??",self.inputitems[inv])
                #print("ye is id 0?",self.inputitems,self.genactive)
                # print(len(inv) + len(self.items) <= self.maxitem)
                self.inputitems.append(inv)
                #self.indi.color = color.green
                self.state = "using"
                #self.poweron()
                return True
