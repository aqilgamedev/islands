from ursina import *
from ursina.prefabs.health_bar import HealthBar

from placeobj import Place
import buildgrid as bg
from ursina.prefabs import health_bar
class Cube(Place):
    def __init__(self):
        super().__init__()
        #self.tile = Place()
        self.nam = "box"
        #self.tile.key = "box"
       # self.nature = False
        self.natural = False
        self.tile.health = 100
        self.tile.name = "box"
        self.c = 100
        self.health = HealthBar(parent=self.tile,x=-.5,value=self.tile.health,show_text=False,scale=(1,0.1))
        self.tile.texture = "brick"
        self.tile.layer = "wall"
        self.health.disable()


    def off(self):
        self.health.disable()

    def update(self):

        if self.tile.health != self.c:
            self.c = self.tile.health
            self.health.value = self.c
            self.health.enable()
            #invoke(self.off,delay=2)

        if self.tile.health <=0:
            del bg.PLACED[(self.tile.position.x,self.tile.position.y)]
            destroy(self.tile)
            destroy(self)
