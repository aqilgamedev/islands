from buildbutton import Building
from improvedinventory import ImprovedInventory
from ursina import *
from creategrid import GridMaker
import missilesystems.radar as mr
from alltile.tree import Tree
from alltile.stone import Stone, Coal, Iron, Raw_Titanium
from items import wrench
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


class createworld(Entity):
    def __init__(self,gridd):
        print(gridd)

        super().__init__()
        #square = Sprite(model="quad",scale = Vec2(1,1),texture="images/pixil-frame-0 (2).png")
        self.grid = gridd
        #self.grid.creatgrid()

        #self.grid.colorit()
        #self.grid.makingofrealmap()
        #chunk = chunksystem.Breakintochunks(grid)
        #chunk.Createchunks()
        #print(grid.gridpos[0,0].layer)
        self.placeriron = objplaceonmap.Placestuff(Iron,15,self.grid)
        self.placercoal = objplaceonmap.Placestuff(Coal,20,self.grid)

        self.placerstone = objplaceonmap.Placestuff(Stone,18,self.grid)
        self.placertree = objplaceonmap.Placestuff(Tree,12,self.grid)

        self.placetitani = objplaceonmap.Placestuff(Raw_Titanium, 3, self.grid)
        self.placetitani.place()

        self.placercoal.place()
        self.placeriron.place()

        self.placerstone.place()
        self.placertree.place()

        self.pause_menu = pm.PauseMenu()
        self.pause_menu.m.enabled = False

        self.r= resnodegen.ResourceNode()
        self.r.getpatches()

        self.r.makevein()

        camera.orthographic = True
        #camera.scale.xy_setter(5)

        self.days = TheCycle()


        en = []
        #for i in range(0,5):
          #  enemy= enmey.Enemy(player.tile,(2, i*2))
           # en.append(enemy)
        #
        #
        self.inv = ImprovedInventory()
        self.playerm = player(self.grid, self.inv)
        self.Building = buildbutton.Building(self.grid,self.inv.ui)
        self.thegun = BaseGun(self.playerm)
        self.gui = GunUi(self.thegun)
        self.bgui = launchb.ButtonUi()

        mrissile = mr.Radar(self.playerm,self.inv,self.Building)
        self.config = wrench.Wrenchui(self.Building.builder)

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

        self.build = Entity(model="quad",z=-3,texture="tilebuild.png")
        self.pause = False
        #import threadpoint
        #threadpoint.save()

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








