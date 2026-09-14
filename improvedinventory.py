from ursina import *
from ursina.prefabs.health_bar import HealthBar
from inventory import *
import buildbutton

class ImprovedInventory(Entity):

    def __init__(self):
        self.ui = Entity(parent=camera.ui)

        self.mainbg = Panel(parent=self.ui, position=(0.7071759, 0.043981492, 0), scale=(.4, window.size[1]),
                            model="quad")

        self.health = HealthBar(parent=self.ui, position=(0.56805557, 0.48305557, 0), scale=(.3, .04))
        super().__init__(parent=self.ui)

        self.inv = LocalInventory()
        self.inv.setif(self.ui)

