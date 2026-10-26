from ursina import *

PLACED = {
} # (x,y):tile



def gettile():
    if mouse.is_outside:
        return False
    mousecords = mouse.world_point
    mx = int(mousecords.x)
    my = int(mousecords.y)
    gridpos = (mx, my)
    if gridpos in PLACED:
        return PLACED[gridpos]


class Storeplace:

    def add(self,pos,tile):
        """
        Just add to the dic PLACED
        :param pos:

        :param tile:
        :return:
        """
        PLACED[pos] = tile
    def checkiffree(self,pos):
        """
        checks if the pos is in PLACED
        :param pos:
        :return:
        """
        if pos in PLACED:
            return False
        else:
            return True

    def load(self,data):
        pass

class hoverch(Entity):
    def __init__(self):
        super().__init__()



    def hovered2(self,tile):
        """

        :param tile:
        check if the player mouse on tile
        :return:
        a bool
        """
        if mouse.is_outside:
            return False
        mousecords = mouse.world_point
        mx = int(mousecords.x)
        my = int(mousecords.y)
        gridpos = (mx, my)
        if (gridpos in PLACED):
            if (tile == PLACED[gridpos]):
                #print(gridpos)
                return True
            else:
                #print(gridpos)
                return False
