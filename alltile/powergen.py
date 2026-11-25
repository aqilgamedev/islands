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
        self.sphere = Entity(model=Circle(30, radius=3.5, thickness=10),
                             color=color.white10, parent=self.tile, z=-2)
        self.solid.collider = SphereCollider(self.solid, radius=4)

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

                #rm = buildgrid.Storeplace()
                #if rm.checkiffree(e.position):
                    #continue
                #rl = buildgrid.PLACED[e.position]

                #print(e.name)

                if hasattr(e,"powergen"):
                    #print("a user of power")
                    if not e in self.blocksinrange:

                        if e.powergen:
                            print("a user of power")
                            self.blocksinrange.append(e)
                # print(silo_hmm.name)

    def poweroff(self):

        if self.inputitems == []:
            self.genactive = False
            self.indi.color = color.red
            self.state = "receieve"
            for i in self.blocksinrange:
                i.pactive = False
        else:
            print(self.inputitems)
            self.inputitems.pop()
            print("pls work")
            self.poweron()


    def poweron(self):
        self.genactive = True
        self.inputitems.pop()
        for i in self.blocksinrange:
            i.pactive = True
        invoke(self.poweroff,delay=self.activetime)

    def specialcook(self):
        check = False
        if inv.ITEMS[self.resneed] -1 >= 0:
            check = True
            inv.ITEMS[self.resneed] -= 1
        else:
            check = False

        if check:
            self.inputitems.append(self.resneed)
            #self.genactive = True
            #true funcs start
            self.indi.color = color.green
            self.state = "using"

            #print("maual activation")


    def update(self):
        if not self.intial:
            self.intializepos()

        if self.genactive:
            self.checker()
        else:
            hoverd = self.builg.hovered2(self)
            if hoverd:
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
            print("started makeing power")



    def deposited(self, inv):
        # print("yea u here",self.state)
        # inv[0] in self.inputitems
        # print("alloy dep")
        if True:
            # print("cond1",inv[0])
            if  inv != self.resneed:
                return
            elif len(self.inputitems) <= self.maxitem:
                # print("??",self.inputitems[inv])

                # print(len(inv) + len(self.items) <= self.maxitem)
                self.inputitems.append(inv)
                self.indi.color = color.green
                self.state = "using"
