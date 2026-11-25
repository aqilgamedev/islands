from ursina import *
import playerbuilldinginputs
import playermovement as pm
import math

import tileobject
import ondestroydrop
from alltile.explostion import *
from placeobj import Place
import inventory  as inv

class Cannonbullet(Entity):
    def __init__(self,gun):
        super().__init__()
        self.bulle = Entity(model="quad",scale=0.2,color=color.black90,parent=self)
        self.bulle.collider = "box"
        #self.bulle.collider = BoxCollider(self.bulle,center=(0,0,-3),size=(0.6,1))
        self.dir = dir
        self.bulle.parent = self
        self.dx = 8*math.sin(gun.rotation_z/180*math.pi)
        self.dy = 8*math.cos(gun.rotation_z/180*math.pi)

    def movedir(self):
        self.bulle.x += self.dx * time.dt* 2
        self.bulle.y += self.dy * time.dt * 2
        #print(self.bulle.position)

    def make_explosion(self,pos):

        # Spawn 20 particles at the given position
        camera_shake(0.2,0.1)
        for i in range(3):
            # Mix colors for a fire effect
            ExplosionParticle(color.orange,position=pos,lifetime=1,scale=.8)
        for i in range(10):
            # Mix colors for a fire effect
            c = random.choice([color.yellow, color.red])
            ExplosionParticle(color.orange,pos,"circle",1,2,1.2,.9)
        for k in range(8):
            ExplosionParticle(color.gray,pos,"",2,3,.2,1)
    def die(self):
        self.make_explosion(self.bulle.world_position)
        self.bulle.enabled = False
        #destroy(self.bulle)
        destroy(self,2)

    def update(self):
        self.movedir()
        #self.bulle.look_at_2d()
        if self.bulle.intersects().hit:
            #print(hasattr(self.bulle.intersects().entity,"layer"),self.bulle.intersects().entity.name)
            if hasattr(self.bulle.intersects().entity,"layer"):
                if self.bulle.intersects().entity.layer == "enemy":
                    self.make_explosion(self.bulle.world_position)
                    self.bulle.intersects().entity.health -= 100
                    #print(self.bulle.intersects().entity.health)
                    #destroy(self.bulle)
                    self.bulle.enabled = False
                    destroy(self, 2)


class Cannon(Place):
    def __init__(self):
        super().__init__()
        self.solid = Entity(parent=self.tile,z=-3,name="not a part",texture="cannonb.png",color=color.white,scale=1)
        #self.tile.visible_self = False
        self.tile.texture = Texture("aniamtion/cannon/cannonb.png")
        self.moving = Entity(model="quad",scale=(3,3),parent=self.tile,color=color.white,z=-3,name="not a part",texture="cannon turr idle.png")
        self.anim = Animation("cannonfire",loop=True,autoplay=False,fps=12,
                                  scale=(3,3),z=-3,position=self.moving.position,parent=self.tile)

        self.movstate = Animator(
            animations={
                "idle":self.moving,
                "shoot":self.anim

            }
        )
        self.movstate.state = "idle"
        self.firing = False
        self.parent = self.tile
        self.tile.name = "cannon"
        self.nam = "cannon"
        #coolings
        self.cooldown = time.dt
        self.timebetw_shots = 3

        self.natural = False
        self.sphere = Entity(model=Circle(30,radius=5, thickness=10), color=color.white10,parent=self.tile,z=-2)
        self.solid.collider = SphereCollider(self.solid,radius=5)
        self.target = None
        self.canta = []
        self.ammostore = 10
        #self.sphere.disable()


    def get_target(self):
        hit = self.solid.intersects(ignore=[self.tile,self.solid,self.sphere])
        if hit.hit:
            #print(hit.entities)
            for e in hit.entities:
                if hasattr(e,"layer"):
                    if e.layer == "enemy":
                        #print("found u")
                        self.target = e

    def setstateidle(self):
        self.movstate.state = "idle"

    def update(self):
        if mouse.is_outside:
            return
        mousex = int(mouse.world_point.x)
        mousey = int(mouse.world_point.y)
        if (mousex,mousey) == (self.tile.x,self.tile.y):
            self.sphere.enable()
            #print("howv")
        else:
            self.sphere.disable()

        self.get_target()



        if self.target != None:
            if not self.target.enabled:
                self.target = None
                invoke(self.setstateidle, delay=1)
                return
            self.firing = True
            if self.target and len(self.gunta) > 0:
                #self.target = None
                #print(self.target)
                self.moving.look_at_2d(self.target)
                self.anim.look_at_2d(self.target)

                #if time.thread_time() - self.coolc> self.hitcool:
                if self.cooldown  < 0:
                    self.cooldown = self.timebetw_shots
                    b = Cannonbullet(self.moving)
                    b.bulle.position = self.tile.position
                    b.bulle.z = -3
                    self.gunta.pop()
                    #print(b.bulle.position)
                    invoke(b.die, delay=2)
                    self.movstate.state = "shoot"
                else:
                    #self.movstate.state = "idle"
                    #invoke(self.setstateidle,delay=3)
                    #print(self.cooldown)

                    self.cooldown -= time.dt
                    self.firing = False
            else:
                self.firing=False

            if self.firing:
                invoke(self.setstateidle, delay=1)
                #self.movstate.state = "shoot"

            #else:
                #self.movstate.state = "idle"
"""
            self.firing = True

            # len(self.gunta) <= 0

            if self.target and len(self.gunta) > 0:
                #self.target = None
                #print(self.target)
                self.moving.look_at_2d(self.target)
                self.anim.look_at_2d(self.target)

                #if time.thread_time() - self.coolc> self.hitcool:
                if self.cooldown  < 0:
                    self.cooldown = self.timebetw_shots
                    b = Bullet(self.moving)
                    #self.gunta.pop() remove later
                    b.bulle.position = self.tile.position
                    b.bulle.z = -3
                    #print(b.bulle.position)
                    invoke(b.die, delay=2)
                else:
                    #print(self.cooldown)
                    self.cooldown -= time.dt
            else:
                self.firing=False

        if self.firing:
            self.movstate.state = "shoot"
        else:
            self.movstate.state = "idle"

"""




