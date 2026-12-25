
from ursina import *
from missilesystems.better_roceket import rocketw
import missilesystems.launchpad as launchpad
from ursina import *

from alltile.explostion import ExplosionParticle, camera_shake
from placeobj import Place
import buildgrid
import missilesystems.missilepartsmakers as missilepartsmakers
import missilesystems.warhead as warhead
class Checkers(Entity):
    def __init__(self,check,checkerpos,silo):
        """

        :param check:
        block to see for
        :param checkerpos:
        the observerpos
        """
        self.square = Entity(model="quad",scale=.1,position=checkerpos,color=color.red)
        self.square.z = -6
        self.stuses = ["inactive","missing","ready"]
        self.status = "inactive"
        super().__init__(parent=self.square)
        self.block_to_check = check
        self.inactive()
        self.checkgiven = ""
        self.silo = silo


    def update(self):
        pg = buildgrid.Storeplace()
        if not pg.checkiffree(self.block_to_check):
            silo_hmm = buildgrid.PLACED[self.block_to_check]
            # print(silo_hmm.name)
            if hasattr(silo_hmm,"makers"):
                self.miss()
                self.checkgiven = silo_hmm.item_makes
                if self.checkgiven in self.silo.parts:
                    self.ready()

                else:
                    if self.checkgiven == "target":
                        if silo_hmm.targetpos != None:
                            self.ready()
                            #print("radarset?")
                            #print(silo_hmm.targetpos)
                    #print("why?")
        else:
            self.inactive()








    def inactive(self):
        self.status = self.stuses[0]
        self.square.color = color.yellow

    def miss(self):
        self.status = self.stuses[1]
        self.square.color = color.red
        #print("yep")


    def ready(self):
        self.status = self.stuses[2]
        self.square.color = color.green



Rockets = []

class RocketSilo(Place):
    def  __init__(self):
        super().__init__()
        self.parent = self.tile
        self.tile.visible_self = False
        self.ready = True
        self.rocket = rocketw()
        self.rocket.b.position = self.tile.position
        self.rocket.b.z = -3.5
        self.silo = launchpad.Silo()
        self.silo.parent = self
        self.target = None
        #self.rocket.b.parent = self

        self.tile.name = "rocketsilo"
        self.nam = "rocketsilo"

        self.multiblock = True
        self.size = (3,3)
        self.cordstoplace = []
        self.parts = []
        c = [-1,1]

        self.rpos = ()

        self.ic = False
        for i in range(1, 5):
            if i == 1:
                for k in c:
                    self.cordstoplace.append((k, 0))
            elif i == 2:
                for k in c:

                    self.cordstoplace.append((0, k))
            elif i == 3:
                for k in c:
                    self.cordstoplace.append((k, k))
            elif i == 4:
                for k in c:
                    self.cordstoplace.append((k, -k))
        self.checkers = []
        Rockets.append(self)



    def Launch(self):
        allset = False
        for c in self.checkers:
            if c.status == "ready":
                allset = True
            else:
                allset = False
                break

        if allset:
            if self.target:
                print(self.target.position)
                self.rocket.setarget(self.target)
                self.Launchrocket()
                self.parts = []

            else:
                self.parts = []

            #invoke(head.explode,delay=8)
            #invoke(self.summonwarhead,delay=5)
            #self.make_explosion(self.targetpos)

    def summonwarhead(self):
        warhead.Warhead(self.target)

    def intializechecker(self):
        self.rpos = (int(self.tile.x),int(self.tile.y))
        d = [-1, 1]
        for x in d:
            chpos = (x, 0)
            obpos = (self.tile.x + (x * 2), self.tile.y)
            c = Checkers(obpos, chpos,self)
            c.square.parent = self.tile

            self.checkers.append(c)

        for x in d:
            chpos = (0,x)
            obpos = (self.tile.x, self.tile.y + (x * 2))
            c = Checkers(obpos, chpos,self)
            c.square.parent = self.tile
            self.checkers.append(c)
        self.ic = True


    def update(self):
        if not self.ic:
            self.intializechecker()

    def newrocket(self):
        self.rocket = rocketw()
        self.rocket.b.position = self.tile.position
        #self.rocket.b.y = -2
        self.rocket.b.z = -3.5
        print("ready")
        self.ready = True

    def Launchrocket(self):
        if self.ready:
        #print(m)
            #self.rocket.b.z = -5
            self.silo.opendoor()
            self.rocket.b.position = self.tile.position


            invoke(self.rocket.launchit,delay=2)
            invoke(self.silo.closedoor,delay=4)
            invoke(self.newrocket,delay=10)
            self.ready = False

