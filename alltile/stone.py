from ursina import *
import tileobject
import ondestroydrop

class Raw_Titanium(tileobject.Tile):
    def __init__(self):
        super().__init__(pos=(0,0,-1))

        treetext =  Texture("titanium/titanium_ore.png")
        self.tile.texture = treetext
        #self.tile.scale = (1,1,1)
        self.tile.collider = "box"
        self.tile.name = "raw titanium"
        self.nam = "raw titanium"
        self.natural = True
        self.whendest = ondestroydrop.Spawnitems(2,"titanium",self)
        self.tile.add_script(self.whendest)

class Stone(tileobject.Tile):
    def __init__(self):
        super().__init__(pos=(0,0,-1))

        treetext =  Texture("images/sandstone.png")
        self.tile.texture = treetext
        #self.tile.scale = (1,1,1)
        self.tile.collider = "box"
        self.tile.name = "stone"
        self.nam = "stone"
        self.natural = True
        self.whendest = ondestroydrop.Spawnitems(2,"stone",self)
        self.tile.add_script(self.whendest)

class Iron(tileobject.Tile):
    def __init__(self):
        super().__init__(pos=(0,0,-1))

        treetext =  Texture("images/iron_rock.png")
        self.tile.texture = treetext
        #self.tile.scale = (1,1,1)
        self.tile.collider = "box"
        self.tile.name = "iron"
        self.nam = "iron"
        self.natural = True
        self.whendest = ondestroydrop.Spawnitems(2,"iron",self)
        self.tile.add_script(self.whendest)

class Coal(tileobject.Tile):
    def __init__(self):
        super().__init__(pos=(0,0,-1))


        treetext =  Texture("images/coal_rock.png")
        self.tile.texture = treetext
        #self.tile.scale = (1,1,1)
        self.tile.collider = "box"
        self.tile.name = "coal"
        self.nam = "coal"
        self.natural = True
        self.whendest = ondestroydrop.Spawnitems(2,"coal",self)
        self.tile.add_script(self.whendest)

