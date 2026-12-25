from ursina import *

import buildgrid
import dronesystem.autofactory as fac
import dronesystem.drones as drones
from buildremoveselect import *
import ast

Dronespaths = {}
STORECHANGES = []

"""
[ the save file
        [
        ?
            [
            STORECHANGES
                39.0,
                82.0
            ]
        ],
        {Dronespaths}
]
"""

def save():
    """
    :return: (storechange in factory , drone paths)
    """
    modify = {}
    for i in Dronespaths:
        start =i.tile.position
        end = Dronespaths[i].tile.position
        #print("look up ")
        sp = f"{(int(start.x),int(start.y))}"
        ep = [int(end.x),int(end.y)]
        modify[sp] = ep

    modifyautofac = []

    for tilei in STORECHANGES:
        pos = (tilei.tile.position.x,tilei.tile.position.y)
        modifyautofac.append(pos)



    return (modify,modifyautofac)






class ConnectDronesPorts(Entity):
    def __init__(self):
        super().__init__()
        self.storeconnectors = []
        self.builg = buildgrid.hoverch()
        self.selected_source = None
        self.drones = []
        self.identicator = Entity(model="cube",scale=1,z=-9)
        self.active = False
        self.pf = buildgrid.Storeplace()

    def upgload(self,data):
        global Dronespaths,STORECHANGES
        for i in data[1]:
            trt = ((i[0]),(i[1]))
            if self.pf.checkiffree(trt):
                continue
            tile = buildgrid.PLACED[trt]

            self.Changetoautomate(tile)
            #STORECHANGES.append(tile)

        #Dronespaths[(self.selected_source,gridpos)] = (clicked_bldg,gridpos)
        if data[0] == {}:
            #print("no right")
            return
        for i in data[0]:
            j = data[0][i]
            #print(data[0][i])
            source = buildgrid.PLACED[ast.literal_eval(i)]
            targetr = buildgrid.PLACED[(j[0],j[1])]
            self.drones.append(
                drones.TransportDrone(source=source,
                                      target=targetr))
            Dronespaths[source] = targetr
            source.indit.world_position = (targetr.tile.x,targetr.tile.y)
            targetr.indit.world_position = (source.tile.x,source.tile.y)


    def Changetoautomate(self,tilei):

        newfac =fac.AutoCrafter(tilei)
        STORECHANGES.append(newfac)
        buildgrid.PLACED[(tilei.tile.position.x,tilei.tile.position.y)] = newfac
        self.storeconnectors.append(newfac)

    def update(self):
        global Dronespaths,STORECHANGES
        for i in self.storeconnectors:
            #lag inducer
            if i:
                pass
            else:
                print_info("removed yea")
                self.storeconnectors.remove(i)
                STORECHANGES.remove(i)

        deleate = None
        for i,j in Dronespaths.items():
            if i and j:
                pass 
            else:
                print_info("removed pathway")
                deleate = i

                #self.storeconnectors.remove(i)
                #self.storeconnectors.remove(j)
        if deleate != None:
            Dronespaths.pop(i)

    def input(self,key):
        if not self.active:
            self.selected_source = None
            return
        #Drone Stuff
        tile = None
        if key == "right mouse down":
            mousecords = mouse.world_point

            mx = int(mousecords.x)
            my = int(mousecords.y)
            gridpos = (mx, my)
            if mx < 0 or my < 0:
                pass
            else:
                if not self.pf.checkiffree(gridpos):
                    tile = buildgrid.PLACED[gridpos]
           # print(tile)
            if hasattr(tile, "factory"):
                if tile in self.storeconnectors:
                    return
                self.Changetoautomate(tile)
                print("connecto")

            if hasattr(tile, "drposrt"):

                clicked_bldg = tile
                if (clicked_bldg) in Dronespaths:
                    return
                #print("yep" , "no")
                print(clicked_bldg.drposrt,"let seee")
                if self.selected_source is None:
                    #print("help?")
                    if clicked_bldg.drposrt:
                        return
                    # Step 1: Select source
                    #print("step2")
                    self.selected_source = clicked_bldg
                    #print(self.selected_source.nam)
                    self.identicator.enabled = True
                    self.identicator.position = self.selected_source.position
                    #clicked_bldg.color = color.white
                else:
                    if not clicked_bldg.drposrt:
                        return
                    if (clicked_bldg) in Dronespaths:
                        return

                    self.identicator.enabled = False
                    # Step 2: Select destination and spawn drone

                    if clicked_bldg != self.selected_source:

                        #print(clicked_bldg, "getting source now")

                        self.drones.append(
                            drones.TransportDrone(source=self.selected_source,
                                           target=clicked_bldg))
                        Dronespaths[(self.selected_source)] = (clicked_bldg)
                        self.selected_source.indit.world_position = (clicked_bldg.tile.world_position.x,clicked_bldg.tile.world_position.y)
                        clicked_bldg.indit.world_position = (self.selected_source.tile.x,self.selected_source.tile.y)

                        #print(self.drones)

                        self.selected_source = None

                    # Reset selection color

                    #self.selected_source.color = color_map.get(self.selected_source.building_type, color.gray)
                    selected_source = None



