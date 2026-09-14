from ursina import *
from ursina import time
from ursina.prefabs.platformer_controller_2d import PlatformerController2d
from ursina.scripts.noclip_mode import NoclipMode2d
from ursina.prefabs.health_bar import HealthBar

from buildgrid import Storeplace
from tileobject import Tile


class player(Entity):
    def __init__(self,grid,ui):
        self.gridbict = grid.gridpos
        self.speed = 0.1
        self.tile = Entity(model="quad",color=color.brown,position=(21.958902, 30.367857,-3))
        super().__init__(parent=self.tile)
        self.tile.position.z = -3
        self.tile.health = 100
        self.tile.collider = "box"
        self.dir = "down"
        self.moving = True
        self.tile.scale = (0.5, 0.5)
        self.tile.visible_self = False
        self.dead = False

        self.movings = Entity(parent=self.tile,scale=(.5,.5))
        self.animations = Animator(
            animations={
                "walkfront":Animation("walkfr",loop=True,parent=self.movings,autoplay=False),
                "walkback":Animation("backm",loop=True,parent=self.movings,autoplay=False),
                "walkright": Animation("sideright_moving", loop=True, parent=self.movings,
                                       autoplay=False,scale=8.5,fps=16),
                "walkleft": Animation("sideleft", loop=True, parent=self.movings, autoplay=False,scale=8.5,fps=16)
            }
        )

        self.idles = Entity(parent=self.tile,scale=(.5,.5))
        #self.death =
        self.idleanim = Animator(
            animations={
                "dead":Animation("dead",loop=False,parent=self.idles,autoplay=False),
                "idlef":Animation("idlef",loop=True,parent=self.idles,autoplay=False),
                "idleb":Animation("idleb",parent=self.idles,autoplay=False),
                "idler":Animation("idleright",parent=self.idles,autoplay=False,scale=8.5,fps=16),
                "idlel":Animation("idleleft",parent=self.idles,autoplay=False,scale=8.5,fps=16)

            }
        )

        self.placementgrid = Storeplace()
        self.tile.name = "cat"
        self.health = ui.health
        self.tile.dam = self.damage
        self.spawnonland()
        self.animations.state = "walkfront"
        self.idles.disable()


    def damage(self,v):
        self.tile.health -= v
        self.health.value = self.tile.health

    def spawnonland(self):
        paceableland = []
        for obj in self.gridbict:
            if (self.gridbict[obj].layer == "land"):
                paceableland.append(obj)
            # print(self.gridbict[obj].layer)
        # print(len(paceableland))
        placed = 0
        while placed <= 1:
            tile = random.choice(paceableland)
            if self.placementgrid.checkiffree(tile):
                #o = self.obj()
                self.tile.position = tile[0], tile[1], -3
                #self.placementgrid.add(tile, o)
                #paceableland.remove(tile)
                placed += 1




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



    def update(self):
        camera.position = (self.tile.position.x, self.tile.position.y, -20)
        if self.tile.health <=0:
            self.idles.enable()
            self.idleanim.state = "dead"

            self.movings.disable()
            self.dead = True


        hit_info = self.tile.intersects()
        #print(self.tile.z)
        if hit_info.entity != None:
            if (hasattr(hit_info.entity,"layer")):
                if hit_info.entity.layer == "enemy":
                    pass
            #print(hit_info.entity.name)
        hittup = raycast(self.tile.position,self.tile.up,1,ignore=[self.tile])
        hittdown = raycast(self.tile.position, self.tile.down, 1, ignore=[self.tile])
        hittright = raycast(self.tile.position, self.tile.right, 1, ignore=[self.tile])
        hittleft = raycast(self.tile.position, self.tile.left, 1, ignore=[self.tile])
        #up
        if hittup.hit and held_keys["w"] and self.dead != True:
            if hittup.entity.name == "not a part":
                #self.tile.y += held_keys["w"] *4 *time.dt
                #self.tile.y += held_keys["w"] * 4 * time.dt
                if held_keys["w"]:
                    self.dir = "up"
                    self.moving = True
            else:
                pass
        else:
            if held_keys["w"]:
                self.dir = "up"
                self.moving = True
            #self.tile.y += held_keys["w"] * 4 * time.dt
            #print(self.dir)
            #self.tile.y += held_keys["w"] * 4 * time.dt


        #down
        if hittdown.hit and held_keys["s"]  and self.dead != True:
            if hittdown.entity.name == "not a part":
                #self.tile.y -= held_keys["s"] *4 *time.dt
                if held_keys["s"]:
                    self.dir = "down"
                    self.moving = True
            else:
                pass
        else:
            if held_keys["s"]:
                self.dir = "down"
                self.moving = True
            #self.tile.y -= held_keys["s"] * 4 * time.dt

        ##RIGHT##

        if hittright.hit:
            if hittright.entity.name == "not a part":
                #self.tile.x += held_keys["d"] *4 *time.dt
                if held_keys["d"]:
                    self.dir = "right"
                    self.moving = True

        else:
            #self.tile.x += held_keys["d"] * 4 * time.dt
            if held_keys["d"]:
                self.dir = "right"
                self.moving = True

        ##LEFT##
        if hittleft.hit:
            if hittleft.entity.name == "not a part":
                #self.tile.x -= held_keys["a"] * 4 * time.dt
                if held_keys["a"]:
                    self.dir = "left"
                    self.moving = True


        else:
            if held_keys["a"]:
                self.dir = "left"
                self.moving = True
            #self.tile.x -= held_keys["a"] * 4 * time.dt

        #if True:
        #print(self.dir)
        if self.dead != True:
            if self.moving:
                self.idles.disable()
                self.movings.enable()
                if self.dir == "up":
                    self.moveup()
                    #self.tile.y += held_keys["w"] * 4 * time.dt
                elif self.dir == "down":
                    self.movedown()
                if self.dir == "right":
                    self.moveright()
                elif self.dir == "left":
                    self.moveleft()

            else:
                #print("stopd")
                self.idles.enable()
                self.movings.disable()
                if self.dir == "up":
                    self.idleanim.state = "idleb"
                elif self.dir == "down":
                    self.idleanim.state = "idlef"
                elif self.dir == "right":
                    self.idleanim.state = "idler"
                else:
                    self.idleanim.state = "idlel"




        self.moving = False

        #self.tile.position = self.tile.forward* held_keys["j"] * 2 * time.dt

        #self.tile.position.z = -3


