from ursina import *

from alltile.explostion import *


class Warhead(Entity):
    def __init__(self,pos):
        super().__init__()
        self.position = pos
        self.scale = 1
        self.model = "quad"
        self.collider = "box"
        self.z= -4


    def make_explosion(self):

        # Spawn 20 particles at the given position
        camera_shake(0.2,0.1)
        for i in range(50):
            s = ExplosionParticle(color.orange, lifetime=3, speedi=1, speedf=1.5, position=self.position, scale=2)
            s.z = -4

    def explode(self):
        #print(self.intersects())
        if hasattr(self.intersects().entity,"name"):
            if self.intersects().entity.name == "nest":
                nest = self.intersects().entity
                nest.health -= 100
        self.make_explosion()


