from ursina import  *

import inventory
from items.basicitem import item


class Titanium(Entity):
    def __init__(self):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = "titanium/titanium_i.png"
        self.item.name =  "raw titanium"
        self.tex = "titanium/titanium_i.png"
        self.nam =  "raw titanium"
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


class Stone(Entity):
    def __init__(self):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = "images/sandstvein (3).png"
        self.item.name =  "stone"
        self.tex = "images/sandstvein (3).png"
        self.nam =  "stone"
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


class Coal(Entity):
    def __init__(self):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = "images/coal.png"
        self.item.name =  "coal"
        self.tex = "images/coal.png"
        self.nam =  "coal"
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



class Iron(Entity):
    def __init__(self):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = "images/ironvein (2).png"
        self.item.name =  "iron"
        self.tex = "images/ironvein (2).png"
        self.nam =  "iron"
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

class Wood(Entity):
    def __init__(self):
        self.item = Entity(model="quad")
        self.item.scale = (0.5,0.5)
        self.item.z = -3
        self.item.layer = "item"
        super().__init__(parent=self.item)
        self.item.texture = "images/logs.png"
        self.item.name =  "wood"
        self.tex = "images/logs.png"
        self.nam =  "wood"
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

