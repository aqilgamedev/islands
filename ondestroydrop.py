from ursina import *
import items.allitems as iall
import random
class Spawnitems(Entity):
    def __init__(self,amount,key,parent):
        self.item = iall.ITEMSALL[key]
        self.amount = amount
        self.pos = parent
        self.notspawned = True
        super().__init__(parent=scene)

    def update(self):
        self.spawn()

    def spawn(self):
        if self.pos.destroyed and self.notspawned == True:
            for i in range(self.amount):
                ite= self.item()
                pos = self.pos.tile.position

                ite.item.position = (pos.x +i,pos.y+i,-3)

            self.notspawned = False

