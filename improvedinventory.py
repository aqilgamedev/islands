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
        self.helpi = Button(text="H",parent=self.ui,position=(0.53194445, 0.2361111, 0),scale=.05)
        self.helpi.tooltip = Tooltip(text="Shows amount of item u have in inventory")

        self.helpB = Button(text="H", parent=self.ui, position=(0.53194445, 0.1361111, 0), scale=.05)
        self.helpB.tooltip = Tooltip(text="Building menu select a block to start building")
        self.inv = LocalInventory()
        self.inv.setif(self.ui)

