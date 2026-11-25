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


    return (modify,STORECHANGES)






class ConnectDronesPorts(Entity):
    def __init__(self):
        super().__init__()
        self.storeconnectors = []
        self.builg = buildgrid.hoverch()
        self.selected_source = None
        self.drones = []
        self.identicator = Entity(model="quad",scale=10,z=-5)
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
            self.drones.append(
                drones.TransportDrone(source=buildgrid.PLACED[ast.literal_eval(i)],
                                      target=buildgrid.PLACED[(j[0],j[1])]))
            Dronespaths[buildgrid.PLACED[ast.literal_eval(i)]] = buildgrid.PLACED[(j[0],j[1])]


    def Changetoautomate(self,tilei):
        STORECHANGES.append((tilei.tile.position.x,tilei.tile.position.y))
        newfac =fac.AutoCrafter(tilei)
        buildgrid.PLACED[(tilei.tile.position.x,tilei.tile.position.y)] = newfac
        self.storeconnectors.append(newfac)

    def update(self):
        global Dronespaths
        for i in self.storeconnectors:
            #lag inducer
            if i:
                pass
            else:
                print_info("removed yea")
                self.storeconnectors.remove(i)

        deleate = None
        for i,j in Dronespaths.items():
            if i in scene.entities and j in scene.entities:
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
            print(tile)
            if hasattr(tile, "factory"):
                if tile in self.storeconnectors:
                    return
                self.Changetoautomate(tile)
                print("connecto")

            if hasattr(tile, "drposrt"):

                clicked_bldg = tile
                if (clicked_bldg) in Dronespaths:
                    return
                print("yep" , "no")
                print(clicked_bldg.drposrt,"let seee")
                if self.selected_source is None:
                    print("help?")
                    if clicked_bldg.drposrt:
                        return
                    # Step 1: Select source
                    print("step2")
                    self.selected_source = clicked_bldg
                    print(self.selected_source.nam)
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

                        print(clicked_bldg, "getting source now")

                        self.drones.append(
                            drones.TransportDrone(source=self.selected_source,
                                           target=clicked_bldg))
                        Dronespaths[(self.selected_source)] = (clicked_bldg)
                        #print(self.drones)

                        self.selected_source = None

                    # Reset selection color
                    color_map = {'core': color.azure, 'factory': color.orange}
                    #self.selected_source.color = color_map.get(self.selected_source.building_type, color.gray)
                    selected_source = None



