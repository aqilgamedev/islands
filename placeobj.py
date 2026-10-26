from ursina import *

class Place(Entity):
    def __init__(self):
        self.tile = Entity(model="quad",position=(0,1,-3),scale=1,color=color.white)
        self.layer = ""
        self.tile.collider = "box"
        self.gridsize = (1,1)
        self.key = ""
        self.tile.ppu = 10
        texture = Texture("images/pixil-frame-0 (2).png")
        #self.tile.texture = texture
        self.pos = self.tile.world_position
        self.rotate = self.tile.world_rotation
        self.scripts = []
        self.active = True
        super().__init__()

    def settexture(self,texture):
        self.tile.texture = Texture(texture)


    def update(self):
        for s in self.scripts:
            s()

    def addscript(self,script):
        self.scripts.append(script)