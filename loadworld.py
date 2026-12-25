import json

from ursina import *

import buildbutton
import buildgrid

import alltile.obj as objs
from alltile.tree import Tree
from alltile.stone import Stone, Coal, Iron, Raw_Titanium
import ast
import inventory
#rest all
from buildbutton import Building,blocksload
from improvedinventory import ImprovedInventory
from ursina import *
import missilesystems.radar as mr
from items.guns.gunscript import BaseGun, GunUi
import objplaceonmap
import chunksystem
from daynightcycle import TheCycle
from playermovement import player
import buildbutton
import wavesystems.waves as wave
import wavesystems.spawners as sp
import resnodegen
import  mainmenu.pausemenu as pm

import items.launchbutton as launchb
import buildremoveselect as brs
import items.wrench as wrench
import wavesystems.enemynests as nestload
import dronesystem.savelogisticinsql as loadcsvd
nature = {
    "tree":Tree,
    "stone":Stone,
    "iron":Iron,
    "coal":Coal,
    "raw titanium":Raw_Titanium
}

"""
0:blocks,
1:player
2:blocksstored,
3:items
4:resource nodes
5:[wave ammount,wavecount]
6:daynight
7:(STORECHANGES,Dronespaths)
8:nest pos
"""

class LoadWorld(Entity):
    def __init__(self, gridd):
        #global blocks
        #print(gridd)

        super().__init__()
        #square = Sprite(model="quad",scale = Vec2(1,1),texture="images/pixil-frame-0 (2).png")
        self.grid = gridd
        #self.grid.creatgrid()

        #self.grid.colorit()
        #self.grid.makingofrealmap()
        #chunk = chunksystem.Breakintochunks(grid)
        #chunk.Createchunks()
        #print(grid.gridpos[0,0].layer)
        #load all obj
        rocket = []
        self.datar = None
        with open("truedata.json","r") as load:
            self.datar = json.load(load)


        save = buildgrid.Storeplace()
        #place the blocks
        blocksload(self.datar[2])
        builder = brs.Buildingsustem()
        blockss =   self.datar[0]
        all = Entity()
        for bl in blockss:
            pos = ast.literal_eval(bl)
            #print(pos)
            if blockss[bl] in nature:
                obj = nature[blockss[bl]]()
                obj.tile.position = pos[0], pos[1], -3
                obj.tile.parent = all
                save.add(pos, obj)
            else:
                #ch = objs.AllPlace[blocks[bl]]()
                #if hasattr(ch,"multiblock"):
                builder.build(pos, blockss[bl])
                #print(blockss[bl])

                #obj = objs.AllPlace[blocks[bl]]()

            #obj.tile.position.z = -3

        all.combine()

        playerp = self.datar[1]
        inventory.ITEMS = self.datar[3]
        rd = self.datar[4]
        frd = {}
        for i in rd:
            frd[ast.literal_eval(i)] = rd[i]

        self.pause_menu = pm.PauseMenu()
        self.pause_menu.m.enabled = False

        self.r= resnodegen.ResourceNode()
        self.r.loadvein(frd)

        #self.r.makevein()

        camera.orthographic = True
        #camera.scale.xy_setter(5)

        self.days = TheCycle()
        self.days.load(self.datar[6])


        en = []
        #for i in range(0,5):
          #  enemy= enmey.Enemy(player.tile,(2, i*2))
           # en.append(enemy)
        #
        #
        self.inv = ImprovedInventory()
        self.playerm = player(self.grid, self.inv)
        self.playerm.tile.position = playerp["pos"]
        #self.playerm.tries = playerp["tries"]
        #buildscript
        self.Building = buildbutton.Building(self.grid,self.inv.ui)
        self.thegun = BaseGun(self.playerm)
        #special items
        self.gui = GunUi(self.thegun)
        self.bgui = launchb.ButtonUi()
        #not yet in createwrld
        self.config = wrench.Wrenchui(self.Building.builder)

        self.config.load(self.datar[7])

        mrissile = mr.Radar(self.playerm,self.inv,self.Building)
        nestpos = self.datar[8]

        nestload.loadnest(nestpos)

        #for i in nestpos:
          #  nestload.TNests(i)




        #inv.setif()
        #inv.closeinv()


        #print(len(self.spawner.spawnpoint))
        #spawner.spawnfunce()
        #invebutton = Button(
            #parent=camera.ui,
            #position=(.0,-.4),
           # scale=(.1,.1),

        #)
        camera.position = Vec3(28, 34, -20)

        camera.fov = 10
        camera.far = 2
        self.spawner = sp.spawner(self.grid, self.playerm)
        self.spawner.spawnpointsetter()
        self.wavev = wave.WaveUI(self.spawner,self.days)
        self.wavev.load(self.datar[5])

        loadcsvd.loadfromcsv()

        self.build = Entity(model="quad",z=-3,texture="tilebuild.png")
        self.pause = False




    def update(self):
        if self.Building.builder.currentstate == "build":
            m = mouse.world_point
            self.build.position = (int(m.x),int(m.y))
        #camera.position = (self.playerm.tile.position.x, self.playerm.tile.position.y,-20)
            #print(camera.position)
        pos = (self.playerm.tile.position.x,self.playerm.tile.position.y)
        camera.far = 2
            #player.tile.position.z = -3
            #if(chunk.checkifinsamechunks(pos) != True):
                #chunk.offalchunks()
               # chunk.loadchunks(pos)
           # grid.reloadtexture()
           #grid.colorit()

    def pausee(self):
        self.pause_menu.enablem()
        self.pause = False

    def input(self,key):
        uioff = False
        def uiofset(s):
            global uioff
            uioff = s





        #honorable_mention = Button(text="honorable mention", pressed_sound=Audio("karthik.m4a", autoplay=False),
       #                            scale=(.3, .1), position=(-0.4, -0.4))

        if key == "h":
            if uioff != True:
                camera.ui.disable()
                uiofset(True)
            else:
                camera.ui.enable()
                uiofset(False)
        if key == 'escape':
            print("unpause")
            self.pausee()
                # Otherwise, pause it


