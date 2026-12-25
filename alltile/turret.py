from ursina import *
from ursina.ursinastuff import invoke

import playerbuilldinginputs
import playermovement as pm
import math

import tileobject
import ondestroydrop
from alltile.explostion import *
from placeobj import Place
import inventory  as inv

class Bullet(Entity):
    def __init__(self,gun):
        super().__init__()
        self.bulle = Entity(model="cube",scale=0.2,color=color.black90,parent=self)
        self.bulle.collider = "box"
        #self.bulle.collider = BoxCollider(self.bulle,center=(0,0,-3),size=(0.6,1))
        self.dir = dir
        self.bulle.parent = self
        self.dx = 8*math.sin(gun.rotation_z/180*math.pi)
        self.dy = 8*math.cos(gun.rotation_z/180*math.pi)

    def smoke(self,pos):
        camera_shake(0.01, 0.03)
        # Spawn 20 particles at the given position
        for i in range(2):
            # Mix colors for a fire effect
            ExplosionParticle(color.orange, position=pos, lifetime=.7, scale=.12)

        for i in range(4):
            # Mix colors for a fire effect
            c = random.choice([color.yellow, color.red])
            ExplosionParticle(color.orange, pos, "circle", .5, .6, .15, .4)
        for k in range(3):
            ExplosionParticle(color.gray, pos, "", 2, 5, .11, .5)



        return "done"

    def movedir(self):
        self.bulle.x += self.dx * time.dt* 2
        self.bulle.y += self.dy * time.dt * 2
        #print(self.bulle.position)
    def die(self):
        c = self.bulle.world_position
        self.smoke(c)
        self.bulle.enabled = False
        #destroy(self.bulle)
        destroy(self)

    def update(self):
        self.movedir()
        if self.bulle.intersects().hit:
            #print(hasattr(self.bulle.intersects().entity,"layer"),self.bulle.intersects().entity.name)
            if hasattr(self.bulle.intersects().entity,"layer"):
                if self.bulle.intersects().entity.layer == "enemy":
                    s = self.smoke(self.bulle.world_position)
                    self.bulle.intersects().entity.health -= 10
                    #print(self.bulle.intersects().entity.health)
                    #destroy(self.bulle, 2)
                    self.bulle.enabled = False
                    destroy(self, 2)



class turret(Place):
    def __init__(self):
        super().__init__()
        self.solid = Entity(parent=self.tile,z=-3,name="not a part",texture="images/turretbase (2).png",color=color.white,scale=1)
        #self.tile.visible_self = False
        self.tile.texture = Texture("images/turretbase (2).png")
        self.moving = Entity(model="quad",scale=(.9,0.9),parent=self.tile,color=color.white,z=-3,name="not a part",texture="images/idleturretp.png")
        self.anim = Animation("turretshooter",loop=True,autoplay=False,
                                  scale=(.9,0.9),z=-3,position=self.moving.position,parent=self.tile)

        self.movstate = Animator(
            animations={
                "idle":self.moving,
                "shoot":self.anim

            }
        )
        self.movstate.state = "idle"
        self.firing = False
        self.parent = self.tile
        self.tile.name = "gun turret"
        self.nam = "gun turret"
        self.gunta = []
        self.ammostore = 80
        #coolings
        self.cooldown = time.dt
        self.timebetw_shots = 0.1

        self.last_target_check = 0
        self.target_check_interval = 0.2

        self.natural = False
        self.sphere = Entity(model=Circle(30,radius=4.5, thickness=10), color=color.white10,parent=self.tile,z=-2)
        self.solid.collider = SphereCollider(self.solid,radius=5)
        self.target = None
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

    def update(self):
        if not mouse.is_outside:
            mousex = int(mouse.world_point.x)
            mousey = int(mouse.world_point.y)
            if (mousex,mousey) == (self.tile.x,self.tile.y):
                self.sphere.enable()
                #print("howv")
            else:
                self.sphere.disable()

        #self.get_target()

        # Throttled target searching to save CPU cycles
        current_time = time.time()
        if current_time - self.last_target_check >= self.target_check_interval:
            self.get_target()
            self.last_target_check = current_time

        if self.target != None :
            if not self.target.enabled:
                self.target = None
                self.firing = False
                return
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
                    self.gunta.pop()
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






