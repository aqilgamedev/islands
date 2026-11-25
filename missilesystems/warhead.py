from ursina import *

from alltile.explostion import *


class Warhead(Entity):
    def __init__(self,pos):
        super().__init__()
        self.position = pos
        self.scale = .5
        self.model = "quad"
        self.collider = "box"
        self.warehead = Entity(model="cube",z=-4,collider="box",color=color.black)
        self.warehead.position = (self.position.x,self.position.y+20,-4)
        self.z= -4




    def movewarhead(self):
        self.warehead.look_at_2d(self)
        to_player = self.position - self.warehead.position
        # self.enemy.z = -3
        to_player.z = 0
        dist_to_player = to_player.length()

        # print(self.spawn.active)

        move_dir = to_player.normalized()
        final_dir = (move_dir * 1.5).normalized()
        self.warehead.position += final_dir*4*time.dt


    def update(self):
        hits = self.warehead.intersects()
        self.movewarhead()
        print(self.position <= self.warehead.position)
        if distance(self.position,self.warehead.position) <=2:
            self.explode()
            invoke(self.disablall,delay=2)

    def disablall(self):
        self.disable()
        self.warehead.disable()

    def make_explosion(self):
        #print_info("where are u")
        # Spawn 20 particles at the given position
        camera_shake(0.2,0.1)
        for i in range(50):
            s = ExplosionParticle(color.orange, lifetime=3, speedi=1, speedf=1.5, position=self.position, scale=2)
            s.z = -4
        crater = Entity(model="quad",texture="images/crater.png",position=(self.position[0],self.position[1],-4),scale=3)

    def explode(self):
        #print(self.intersects())
        if hasattr(self.intersects().entity,"name"):
            if self.intersects().entity.name == "nest":
                nest = self.intersects().entity
                nest.health -= 100
        self.make_explosion()


