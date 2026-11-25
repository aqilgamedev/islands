import random

from ursina.ursinastuff import invoke

import wavesystems.enemyai as waveen
from ursina import *
import playermovement
import placeobj as pb
import items.basicitem as ib
import tileobject as tb
from buildgrid import Storeplace
from wavesystems.properbuffenemy import BuffEnemy
#import wavesystems.enemyai as waveen
import wavesystems.enemynests as nests

ENEMYTYPE = {
    "smalldude": waveen.Enemy,
    "buffdude": BuffEnemy,
}






import buildgrid
Wave1 = ["smalldude","smalldude","smalldude","smalldude"]

Spawned = 0
class spawner(Entity):
    def __init__(self, gridmaker,player):
        self.wave = []
        super().__init__()
        self.player = player
        self.spawnpoint = []
        self.grid = gridmaker
        self.gridbict = self.grid.gridpos
        self.placementgrid = Storeplace()
        self.enemyleft = 0
        self.count = 0
        self.wavesgone = False
        self.active = []
        self.deactive = []

    def update(self):
        pass


        #print("nest form spawner", len(self.spawnpoint))

    def setwaveparam(self,enme):
        self.wave = enme
        self.enemyleft = len(enme)

    def spawnfunce(self):
        if self.spawnpoint != []:
            print("nest form spawner", len(self.spawnpoint))
            #print(self.spawnpoint)
            try:
                point = self.spawnpoint[self.count]
            except:
                invoke(self.spawnfunce, delay=2)
            deaden = len(self.deactive)
            enn = None
            #for i in range(deaden):
            if deaden == 0:
                enn = ENEMYTYPE[self.wave.pop()](self.player.tile,point,self).enemy
            else:
                offenemy = self.deactive.pop()
                enn = offenemy.reactive(self.player.tile, point)

                self.wave.pop()
            #enn.y *= 2

            self.active.append(enn)
            print(len(self.active))
            self.count += 1
            if self.count == len(self.spawnpoint):
                self.count=0

        if self.wave != []:
            print("still present")
            invoke(self.spawnfunce,delay=2)




    def spawnpointsetter(self):
        spawnable = []
        # print(self.gridbict[obj].layer)
        # print(len(paceableland))
        placed = 0

        pos = self.player.position
        ps = 40
        #top = Entity(parent=self.player,y=ps,model="quad",color=color.red,z=-4)
        #down = Entity(parent=self.player, y=-ps, model="quad", color=color.red, z=-4)

        #right = Entity(parent=self.player, x=ps, model="quad", color=color.red, z=-4)
        #left = Entity(parent=self.player, x=-ps, model="quad", color=color.red, z=-4)
        #self.spawnpoint = [top,down,right,left]
        self.spawnpoint = []




        for i in nests.Nests:
            n = nests.Nests[i]
            for s in n:
                spawnable.append(s)

        self.spawnpoint = spawnable
        #print("help me")
        #print(nests.Nests)



        if not self.wavesgone:
            invoke(self.spawnpointsetter,delay=2)





