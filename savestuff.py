from ursina import *
import buildgrid
import json
import missilesystems.rocketsilo
from buildbutton import adds
import buildbutton
import inventory
import resnodegen
import dronesystem.connector as conns
import dronesystem.savelogisticinsql as savedi
import wavesystems.enemynests as nests

nature = ["coal","iron","stone","tree","raw titanium"]
"""
0:blocks,
1:player
2:blocksstored,
3:items
4:resource nodes
5:[wave ammount,currentwave]
6:[daystime,dayspasse] - daynight cycle
7:(STORECHANGES,Dronespaths)
8:nest pos
"""
class Save:
    def __init__(self,world):
        savedic = []
        blocks = {}
        #cblocdic = blocksdic

        for b in buildgrid.PLACED:
            if hasattr(buildgrid.PLACED[b],"multiblock"):
                blocks[f"{buildgrid.PLACED[b].rpos}"] = buildgrid.PLACED[b].tile.name
                print(buildgrid.PLACED[b].rpos)
            else:
                blocks[f"{b}"] = buildgrid.PLACED[b].tile.name

        for bl in blocks:
            if blocks[bl] in nature:
                pass
            else:
                #adds(blocks[bl],1)
                bbs = buildbutton.blocks
                bbs[blocks[bl]] += 1
                buildbutton.blocks =  bbs



        print(buildbutton.blocks)
        savedic.append(blocks)

        #print("blockss",blocks)
        player = {}
        player["name"] = "player"
        player["pos"] = [world.playerm.tile.position.x,world.playerm.tile.position.y,world.playerm.tile.position.z]
        player["tries"] = world.playerm.tries

        savedic.append(player)
        savedic.append(buildbutton.blocks)
        savedic.append(inventory.ITEMS)
        formatedres = {}
        for rs in resnodegen.Nodes:
            formatedres[f"{rs}"] = resnodegen.Nodes[rs]

        savedic.append(formatedres)
        savedic.append(world.wavev.save())
        savedic.append(world.days.save())
        savedic.append(conns.save())
        savedic.append(nests.savenest())
        #print(conns.save())
        savedi.saveinsql()
        #dump in json file
        with open("truedata.json", "w") as td:
            json.dump(savedic,td,indent=4)



        """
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
        
        """