from ursina import *

import inventory
from inventory import Inventory
class item(Entity):
    def __init__(self,texture,name):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = Texture(texture)
        self.item.name = name
        self.tex = texture
        self.nam = name
        self.item.collider = "box"

    def update(self):

        if not mouse.is_outside:
            try:
                mous = mouse.world_point
                mousex = int(mous.x)
                mousey = int(mous.y)
                if (mousex, mousey) == (self.item.x, self.item.y):
                    destroy(self.item)
                    destroy(self)
                    print((str(self.nam), self.tex))
                    inventory.addtoamount(self.nam, 1)
            finally:
                return





    def spawn(self):
        return item(self.tex,self.item.name)








