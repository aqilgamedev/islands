from ursina import *
from ursina import time
from ursina.prefabs.platformer_controller_2d import PlatformerController2d
from ursina.scripts.noclip_mode import NoclipMode2d
from ursina.prefabs.health_bar import HealthBar

from buildgrid import Storeplace
from tileobject import Tile
import deathstuff.deathscreen as ds

DIRS = (("w", "up"), ("s", "down"), ("d", "right"), ("a", "left"))
IDLE_STATE = {"up": "idleb", "down": "idlef", "right": "idler", "left": "idlel"}





class player(Entity):
    def __init__(self,grid,ui):
        self.gridbict = grid.gridpos
        self.speed = 0.1
        self.tile = Entity(model="quad",color=color.brown,position=(21.958902, 30.367857,-3))
        self.tile.mainh = self
        super().__init__(parent=self.tile)
        self.tile.position.z = -3
        self.tile.health = 100
        self.tile.collider = "box"
        self.dir = "down"
        self.moving = True
        self.tile.scale = (0.5, 0.5)
        self.tile.visible_self = False
        self.dead = False
        self.deathscreen = ds.Deaths(self)
        self.movings = Entity(parent=self.tile,scale=(.5,.5))
        self.tries = 9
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

    def deathscre(self):
        self.deathscreen.tre.enable()


    def restore(self):
        if self.tries > 0:
            self.tile.health = 100
            self.dead = False
            self.idleanim.state = "idlef"
            self.deathscreen.tre.disable()
            self.health.value = self.tile.health
            self.tries -= 1
        else:
            application.quit()

    def update(self):
        camera.position = (self.tile.x, self.tile.y, -20)

        if self.tile.health <= 0 and not self.dead:
            self.idles.enable()
            self.idleanim.state = "dead"
            self.movings.disable()
            self.dead = True
            invoke(self.deathscre,delay=2)

        if self.dead:
            self.moving = False
            self._was_moving = None  # force a refresh if you respawn
            return

        # only raycast in directions the player is actually pressing
        self.moving = False
        for key, direction in DIRS:
            if not held_keys[key]:
                continue
            hit = raycast(self.tile.position, getattr(self.tile, direction),
                          1, ignore=[self.tile])
            if not hit.hit or hit.entity.name == "not a part":
                self.dir = direction
                self.moving = True

        # only toggle the animations when the state changes
        if self.moving != getattr(self, "_was_moving", None):
            self._was_moving = self.moving
            self.idles.enabled = not self.moving
            self.movings.enabled = self.moving

        if self.moving:
            if self.dir == "up":
                self.moveup()
            elif self.dir == "down":
                self.movedown()
            elif self.dir == "right":
                self.moveright()
            elif self.dir == "left":
                self.moveleft()
        else:
            state = IDLE_STATE.get(self.dir, "idlel")
            if self.idleanim.state != state:
                self.idleanim.state = state

        #self.tile.position = self.tile.forward* held_keys["j"] * 2 * time.dt

        #self.tile.position.z = -3


