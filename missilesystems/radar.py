

from ursina import *

from missilesystems import rocketsilo
from placeobj import Place
import buildgrid

Player = None
Buildsystem = None
Truebuilder = None

Radaractivat = False

class Radarblock(Place):
    def __init__(self):
        super().__init__()
        self.parent = self.tile
        self.builg = buildgrid.hoverch()
        self.tile.name = "radar"
        self.makers = True
        self.item_makes = "target"
        self.natural = False
        self.tile.color = color.light_gray
        self.dish = Entity(model="quad",scale=1.5,z=-2,parent=self.tile)
        self.dish.texture=Texture("missilesystems/radarspin.png")
        self.nam = "radar"
        self.silo = None
        self.intial = False
        self.side = []
        self.targetpos = None

        self.marker = self.square = Entity(model="quad",scale=.5,color=color.red)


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
        self.thisradar = False


    def update(self):
        global Radaractivat
        if not Radaractivat:
            self.thisradar = False



        if not mouse.is_outside:
            mousecords = mouse.world_point
            mx = int(mousecords.x)
            my = int(mousecords.y)
            gridpos = (mx, my)
            self.marker.position = gridpos
            if Radaractivat and self.thisradar:
                self.marker.enabled = True
                if (100> mx >0) and ( 100> my >0):
                    self.marker.color = color.red
                    #print("yep")
                else:
                    self.marker.color = color.green
                    if mouse.left:
                        if self.silo:
                            self.targetpos = gridpos
                            self.silo.targetpos = gridpos
                            print("radar in")
                            m = Entity(model="quad",position=gridpos,texture="images/marker.png",scale=2,z=-5)
                            destroy(m,delay=20)
            else:
                self.marker.enabled = False



            # time.dt ensures smooth, frame-rate independent rotation
        self.dish.rotation_z += 60 * time.dt

        hoverd = self.builg.hovered2(self)
        if hoverd:
                # print("hovered me")
            if held_keys["left mouse"] and not Radaractivat:
                Radaractivat = True
                self.thisradar = True

        if not self.intial:
            self.intializepos()
        for p in self.side:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(p):
                silo_hmm =  buildgrid.PLACED[p]
                #print(silo_hmm.name)
                if isinstance(silo_hmm,rocketsilo.RocketSilo):
                    self.silo = silo_hmm



class Radar(Entity):
    def __init__(self,player,ui,builder):
        self.inv = Entity()
        super().__init__(parent=self.inv)
        global Player,Buildsystem,Truebuilder
        Player = player
        Buildsystem = ui
        Truebuilder = builder
        self.activer = False
        self.inv.position = Player.tile.position
        self.radarpresent = False


    def update(self):
        for i in buildgrid.PLACED:
            if not self.radarpresent:
                self.radarpresent = isinstance(buildgrid.PLACED[i], Radarblock)
        #self.radarpresent = any(isinstance(e, Radarblock) for e in scene.entities)

        if Radaractivat:
            Buildsystem.ui.enabled = False
            self.activer = True
            #print(self.radarpresent)
            Player.ignore = True
            Truebuilder.builder.currentstate = "select"

        if self.activer and self.radarpresent:
            #print("help")
            speed = 10
            camera.position = (self.inv.position.x, self.inv.position.y, -20)
            self.inv.y += held_keys["w"] *speed * time.dt
            self.inv.y -= held_keys["s"] * speed * time.dt
            self.inv.x += held_keys["d"] * speed * time.dt
            self.inv.x -= held_keys["a"] * speed * time.dt
            #print("freecam")


    def input(self,key):
        global Player,Buildsystem,Truebuilder,Radaractivat

        if key == "r":
            if not self.activer and self.radarpresent:
                pass
            else :
                Radaractivat = False
                Buildsystem.ui.enabled = True
                Player.ignore = False
                self.activer = False
                Truebuilder.builder.currentstate = "build"


"""
    def moveup(self):
        self.tile.y += held_keys["w"] * 4 * time.dt
        self.animations.state = "walkback"


    def movedown(self):
        self.tile.y -= held_keys["s"] * 4 * time.dt
        self.animations.state = "walkfront"

    def moveright(self):
        self.tile.x += held_keys["d"] * 4 * time.dt

        self.animations.state = "walkright"

    def moveleft(self):
        self.tile.x -= held_keys["a"] * 4 * time.dt

        self.animations.state = "walkleft"
"""


