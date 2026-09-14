from ursina import *
import tileobject
import ondestroydrop

class Tree(tileobject.Tile):
    def __init__(self):
        super().__init__(pos=(0,0,-1))

        treetext =  Texture("images/pine_tree.png")
        self.tile.texture = treetext
        self.tile.scale = (1.5,2,1)
        self.tile.collider = "box"

        self.tile.name = "tree"
        self.nam = "Tree"
        self.natural = True
        self.whendest = ondestroydrop.Spawnitems(2,"wood",self)
        self.tile.add_script(self.whendest)


