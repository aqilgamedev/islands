from ursina import *
import inspect
import playerbuilldinginputs
import playermovement as pm
import math
Gun = [
    {"name":"pistol",
     "cool":0.1,
     "damage":5
     }
]

class Bullet(Entity):
    def __init__(self,gun):
        super().__init__()
        self.bulle = Entity(model="quad",scale=0.2,color=color.white,parent=self)
        self.bulle.collider = "box"
        #self.bulle.collider = BoxCollider(self.bulle,center=(0,0,-3),size=(0.6,1))
        self.dir = dir
        self.dx = 8*math.sin(gun.rotation_z/180*math.pi)
        self.dy = 8*math.cos(gun.rotation_z/180*math.pi)
        self.bulle.world_rotation = gun.world_rotation
        self.bulle.texture = "bullet.png"

    def movedir(self):

        self.bulle.x += self.dx * time.dt* 2
        self.bulle.y += self.dy * time.dt * 2
        #print(self.bulle.position)
    def die(self):
        destroy(self.bulle)
        destroy(self)

    def update(self):
        self.movedir()
        if self.bulle.intersects().hit:
            #print(hasattr(self.bulle.intersects().entity,"layer"),self.bulle.intersects().entity.name)
            if hasattr(self.bulle.intersects().entity,"layer"):
                if self.bulle.intersects().entity.layer == "enemy":
                    self.bulle.intersects().entity.health -= 5
                    self.bulle.intersects().entity.orgg.damged()
                    print(self.bulle.intersects().entity.health)
                    destroy(self.bulle)
                    destroy(self)




class GunUi:
    def __init__(self,basegun):
        self.gunb = Button(scale=0.08,position=(-0.14,-0.4),icon="images/akgun.png")
        self.gun = basegun
        self.activ = True
        self.gunb.on_click = self.active

    def active(self):
        if self.activ:
            self.gun.disablegun()
            self.activ = False
        else:
            self.gun.enablegun()
            self.activ = True




class BaseGun(Entity):
    def __init__(self,pl):
        super().__init__()
        gun = Gun[0]
        self.player = pl
        self.name = gun["name"]
        self.cool = gun["cool"]
        self.ccool = self.cool
        self.damage = gun["damage"]
        self.gunlook = Entity(model="quad",scale=1,color=color.white,parent=self.player.tile,z=-3,texture="images/akgun (2).png",y=-0.3)
        self.gunlook.scale_y = 1.5
        self.mou = Entity(model="quad",z=-3,scale=0.2,parent=self)


    def disablegun(self):
        self.gunlook.disable()
        self.disable()

    def enablegun(self):
        self.gunlook.enable()
        self.enable()

    def update(self):
        if self.player.dir != "down":
            self.gunlook.z = 1
            #print("upp")
        else:
            self.gunlook.z = -0.3
        mous = mouse.world_point
        #print(mous.)
        if not mouse.is_outside:
            self.mou.world_position = (mous.x,mous.y)
        #self.mou.y = mous.y_getter()
        self.gunlook.look_at_2d(self.mou)

        if held_keys["space"]:
            if self.ccool <=0:
                bullet = Bullet(self.gunlook)
                bullet.bulle.position = self.player.tile.position
                invoke(bullet.die,delay=2)
                self.ccool = self.cool
            else:
                self.ccool -= time.dt
            #print(bullet.bulle.position)
            #bullet.vel += self.gunlook.forward * time.dt * 2



