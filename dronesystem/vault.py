from ursina import *
from placeobj import Place

class Vault(Place):
    def __init__(self):
        super().__init__()

        #self.tile.texture = Texture("dronesystem/cargo loader.png")
        self.tile.texture = "dronesystem/vault.png"
        self.tile.name = "vault"
        self.nam = "vault"

        self.items = []
        self.maxitem = 100
        self.itemtype = ""
        self.patners = {}
        self.listc = []
        self.label = Text(
            text=f"{self.items}",
            parent=self.tile,
            position=(0, 0, 0),
            scale=10,
            billboard=True,
            color=color.black
        )

    def register(self,pos):
        self.patners[pos] = True
        self.listc.append(pos)


    def imfullsry(self,pos):
        #if loader full func
        self.patners[pos] = False
        if pos != self.listc[-1]:
            self.patners[self.listc[self.listc.index(pos) + 1]] = True
        else:
            self.patners[self.listc[0]] = True


    def take(self,pos):
        self.patners[pos] =False
        if pos != self.listc[-1]:
            self.patners[self.listc[self.listc.index(pos) + 1]] = True
        else:
            self.patners[self.listc[0]] = True
        #print(self.patners)
        return self.items.pop()
    def update(self):
        self.label.text = f"{len(self.items)}"
        """
        for i in self.patners:
            if i in self.listc:
                pass
            else:
                self.listc.append(i)

        for i in self.listc:
            if self.patners[i]:
                self.patners[i] = False
                if i != len(self.listc)-1:
                    self.patners[self.listc[self.listc.index(i)+1]] = True
                else:
                    self.patners[0] = True"""


    def deposited(self,inv):
        if len(self.items) <= self.maxitem:
            #print(len(inv) + len(self.items) <= self.maxitem)
            if self.items == []:
                self.itemtype = inv
            else:
                if self.itemtype != inv:
                    return  False
            self.items.append(inv)
            return True
        else:
            return False