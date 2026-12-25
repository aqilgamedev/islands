from PIL.ImageOps import scale
from ursina import *

import buildgrid
import tileobject
import ondestroydrop
from placeobj import Place
import inventory  as inv
from ursina.prefabs.health_bar import HealthBar
from ursina.prefabs import health_bar
import resnodegen

class ElectricMiner(Place):
    def __init__(self):
        super().__init__()
        self.health = HealthBar(parent=self.tile, x=-.5, show_text=False, scale=(1, 0.1), max=10)
        self.tile.texture = "images/full mining drill.png"
        self.items = []
        self.active = False
        self.activetime = 10
        self.cact = 10
        self.parent = self.tile
        self.delay = 2
        self.cd = self.delay
        self.type = "stone"
        self.tile.name = "electric miner"
        self.nam = "electric miner"
        self.builg = buildgrid.hoverch()
        self.onres = False

        self.tile.powergen = True
        self.tile.pactive = False

        self.statustext = Text(text="", position=(0, .8), parent=self.tile, scale=10, color=color.red)

        self.label = Text(
            text=f"{len(self.items)}",
            parent=self.tile,
            position=(0, .2, 0),
            scale=10,
            billboard=True,
            color=color.white
        )

        self.intial = False

    def update(self):
        if not self.intial:
            self.intial = True
            pos = (int(self.tile.position.x), int(self.tile.position.y))

            if ((int(self.tile.position.x), int(self.tile.position.y))) in resnodegen.Nodes.keys():
                res = resnodegen.Nodes[((int(self.tile.position.x), int(self.tile.position.y)))]
                self.onres = True
                #self.statustext.text = "feed coal"
                self.statustext.color = color.red
                self.type = res
            else:
                self.statustext.text = "wrong tile"
                return

        if self.tile.pactive:
            self.active = True
            self.statustext.text = "mining"
            self.statustext.color = color.black
            if self.cact < 0:
                # print("yes")
                # self.active = False
                self.cact = self.activetime
                # self.health.disable()

                # self.health.value = self.activetime
            else:
                self.cact -= time.dt
                self.health.value -= 1

            if self.cd <= 0:
                self.cd = self.delay
                # inv.ITEMS[self.type] += 2'
                self.items.append(self.type)
            else:
                self.cd -= time.dt
        self.label.text = f"{len(self.items)}"
            #print_info("started mining")





class StoneMiner(Place):
    def __init__(self):

        super().__init__()
        self.health = HealthBar(parent=self.tile, x=-.5, show_text=False, scale=(1, 0.1),max=10)
        self.tile.texture = "images/stonedrill.png"
        self.active = False
        self.activetime = 10
        self.cact = 10
        self.parent = self.tile
        self.delay = 2
        self.cd = self.delay
        self.type = "stone"
        self.tile.name = "stone miner"
        self.nam = "stone miner"
        self.builg = buildgrid.hoverch()
        self.onres = False
        self.statustext = Text(text="", position=(0, .8), parent=self.tile,scale=8,color = color.red)
        print(self.pos)


    def update(self):
        if ((int(self.tile.position.x), int(self.tile.position.y))) in resnodegen.Nodes.keys():
            res = resnodegen.Nodes[((int(self.tile.position.x), int(self.tile.position.y)))]
            self.onres = True
            self.statustext.text = "feed coal"
            self.statustext.color = color.red
            self.type = res
        else:
            self.statustext.text = "wrong tile"
        if self.onres:
            hoverd = self.builg.hovered2(self)
            if hoverd:
                if held_keys["left mouse"] and self.active != True:
                    if inv.ITEMS["coal"] >0:
                        inv.ITEMS["coal"] -= 1
                        self.active = True
                        self.health.enable()
            if self.active:
                self.statustext.text = "mining"
                self.statustext.color = color.black
                if self.cact < 0:
                    #print("yes")
                    self.active = False
                    self.cact = self.activetime
                    self.health.disable()

                    self.health.value = self.activetime
                else:
                    self.cact -= time.dt
                    self.health.value -= 1


                if self.cd <= 0:
                    self.cd = self.delay
                    inv.ITEMS[self.type] += 2
                else:
                    self.cd -= time.dt