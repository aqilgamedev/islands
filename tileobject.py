from ursina import *

class Tile(Entity):
    def __init__(self,pos):
        self.tile = Entity(model="quad",position=(pos[0],pos[1],0),scale=1,color=color.white,collider="box",name="tile")
        self.layer = ""
        self.tile.ppu = 10
        self.destroyed = False
        texture = Texture("images/pixil-frame-0 (2).png")
        #self.tile.texture = texture
        self.pos = self.tile.world_position
        self.rotate = self.tile.world_rotation
        self.scripts = []
        super().__init__(parent=scene)

    def update(self):
        for s in self.scripts:
            s()

    def addscript(self,script):
        self.scripts.append(script)

