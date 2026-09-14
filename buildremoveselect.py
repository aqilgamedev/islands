from ursina import *
import alltile.obj as objs
import buildgrid
import buildbutton

class Buildingsustem:
    def __init__(self):
        self.buidbuttonmain = buildbutton.blocks
        self.buidbuttonturret = buildbutton.turrets

    def build(self,pos,obj):
        hase = True
        if (obj in self.buidbuttonmain):
            if self.buidbuttonmain[obj] <=0:
                hase = False

        print(obj, self.buidbuttonmain[obj])
        if hase:

            block =  objs.AllPlace[obj]()
            block.tile.position = pos
            g = buildgrid.Storeplace()
            g.add(pos,block)
            if (obj in self.buidbuttonmain):
                #print(self.buidbuttonmain[obj])
                self.buidbuttonmain[obj] = self.buidbuttonmain[obj] - 1

            if hasattr(block, "multiblock"):

                cords = block.cordstoplace
                for i in cords:
                    g.add((pos[0] + i[0], pos[1] + i[1]), block)
                print("placed yesp")
                    #print((pos[0] + i[0], pos[1] + i[1]))
                    #Entity(model="quad",color=color.black,z=-3,position=(pos[0] + i[0], pos[1] + i[1]))
                    #(self.tile.x + i[0], self.tile.y + i[1])


    def remove(self,pos):
        obj = buildgrid.PLACED[pos]

        obj.destroyed = True
        obj.tile.disable()
        #print(obj.nam)
        if True:
            if obj.nam in self.buidbuttonmain or obj.nam in self.buidbuttonturret:
                if(obj.nam in self.buidbuttonmain):
                    #print(self.buidbuttonmain[obj.nam])
                    self.buidbuttonmain[obj.nam] = self.buidbuttonmain[obj.nam] + 1
        if hasattr(obj,"multiblock"):
            c = obj.cordstoplace
            pos2 = obj.rpos
            #print("yea help")
            #print(pos2)
            d = buildgrid.Storeplace()
            for i in c:
                #if (pos2[0] + i[0], pos2[1] + i[1]) != pos2:
                cpos = (pos2[0] + i[0], pos2[1] + i[1])
                #print(cpos)
                if cpos in  buildgrid.PLACED:
                    buildgrid.PLACED.pop((pos2[0] + i[0], pos2[1] + i[1]),None)
            buildgrid.PLACED.pop(pos2)
        else:
            buildgrid.PLACED.pop(pos)
        destroy(obj)


