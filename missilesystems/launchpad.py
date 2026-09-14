from ursina import *


class Silo(Entity):
    def __init__(self):
        super().__init__()
        self.base = Entity(model="quad",texture="rocketpad/l1_silo_1.png",parent=self)
        self.backe = Entity(model="quad",texture="rocketpad/l0_silo_1.png",parent=self,z=1.5)
        self.door1 = Entity(model="quad",texture="rocketpad/l2_silo_1.png",parent=self,z=1)
        self.door2 = Entity(model="quad", texture="rocketpad/l3_silo_1.png",parent=self,z=1)
        self.z = -4
        self.scale = 3
    def opendoor(self):
        self.door1.animate_x(self.door1.x -.2, duration=2)
        self.door2.animate_x(self.door2.x + .2, duration=2)

    def closedoor(self):
        self.door1.animate_x(self.door1.x + .2, duration=2)
        self.door2.animate_x(self.door2.x - .2, duration=2)