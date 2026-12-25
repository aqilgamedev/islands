import random
import wavesystems.enemyai as waveen
from ursina import *
import playermovement
import placeobj as pb
import items.basicitem as ib
import tileobject as tb
from buildgrid import Storeplace
import wavesystems.spawners as wavspan
import random


Costs = {
    "smalldude":10,
    "buffdude":100
}


#dncy - day night cycle

CURRENTwave = 0
class WaveUI(Entity):
    def __init__(self,spawner,dncycycle):
        super().__init__()
        self.statec = dncycycle
        self.wavenum = 0
        self.spawn = spawner
        #self.spawn = wavspan.spawner(grid,player)
        #self.spawn.spawnpointsetter()
        self.wave = Text(text=f"Wave{CURRENTwave}",y=0.38,)
        self.Timefornextwave = 80 #80#40
        self.increment = 10
        self.current = 10#50
        self.waveamount = 10
        self.orgwaveamount = 10
        self.shotimer = Text(text=self.current,y = 0.35)
        self.wavelist = []
        self.dudes = []
        for x in Costs:
            self.dudes.append(x)

    def save(self):
        CURRENTwave = self.wavenum

        return [self.orgwaveamount,CURRENTwave]

    def load(self,amount):
        global CURRENTwave
        print("enemy wave laoding")
        self.waveamount = amount[0]
        self.orgwaveamount = amount[0]
        CURRENTwave = amount[1]
        self.wavenum = CURRENTwave
    def makewave(self):
        #print(Costs.keys())
        while self.waveamount >=10:
            choice = random.choice(self.dudes)
            if Costs[choice] <= self.waveamount:
                self.waveamount -= Costs[choice]
                self.wavelist.append(choice)

    def input(self,key):
        if key == "n":
            self.current = 0



    def update(self):


        if self.spawn.enemyleft ==0:
            self.shotimer.text = int(self.current)
            #print(self.spawn.enemyleft)

            if self.statec.state == "night" and self.current <= 0:
                self.current = self.Timefornextwave
                self.makewave()
                self.spawn.setwaveparam(self.wavelist)
                print(self.wavelist)
                #print(self.spawn.enemyleft)
                wavspan.Wave1 = self.wavelist
                self.spawn.spawnfunce()

                self.wavenum +=1
                self.orgwaveamount += self.increment
                self.waveamount = self.orgwaveamount
                self.orgwaveamount = self.waveamount
                self.wave.text = f"Wave{self.wavenum}"
                print("waveamounts",self.orgwaveamount,self.waveamount)
            else:
                self.current -= time.dt





