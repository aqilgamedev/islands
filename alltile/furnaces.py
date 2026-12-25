from ursina import *
import tileobject
import ondestroydrop
from placeobj import Place
import inventory  as inv
import buildgrid

class StoneFurnace(Place):
    def __init__(self):
        super().__init__()
        self.builg = buildgrid.hoverch()
        self.recipe = {
            "inp":[["stone",2],
                   ["coal",1]],
            "outp":["brick",2]
        }

        self.tile.texture = Texture("images/furnace.png")
        #self.tile.color = color.green
        self.furnanim = {
            "idle": self.tile,
            "on":Animation("stonefurnace",autoplay=False,loop=True,scale=1,parent=self.tile,z=-4),
        }
        #self.wp = WindowPanel(content=())
        #print(self.furnanim["on"].position,self.furnanim["idle"].position)
        self.furnanim["on"].disable()
        #self.tile.scale = (1,0.5,0.1)
        self.tile.name = "stone furnace"
        self.nam = "stone furnace"

        self.natural = False
        self.smeltime = 3
        self.cooking = False
        self.furnanim["idle"].enable()
        self.text = Text("Not Enought",color= color.red)
        self.text.position=world_position_to_screen_position(Vec2(self.tile.x,self.tile.y))
        self.text.y += 0.2
        self.factory = True
        print(self.text.position)


        #self.whendest = ondestroydrop.Spawnitems(2,"gem",self)
        #self.tile.add_script(self.whendest)
        #self.furnanim = "idle"





    def cancraft(self,rec):
        for x in rec["inp"]:
            if inv.ITEMS[x[0]] - x[1] >= 0:
                return  True
            else:
                return  False

    def nowcooking(self):
        self.cooking = True


        #self.tile.enable()
        if self.cancraft(self.recipe):
            self.furnanim["on"].enable()
            self.furnanim["on"].start()
            # self.furnanim["idle"].disable()
            print(self.furnanim["on"].position)
            for i in self.recipe["inp"]:
                inv.ITEMS[i[0]] = inv.ITEMS[i[0]] - i[1]
            invoke(self.cook,delay=self.smeltime)


    def cook(self):
        outp = self.recipe["outp"]
        self.furnanim["on"].finish()
        self.furnanim["on"].disable()
        inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]
        print("hovered me")
        self.cooking = False
        print(self.cooking)


    def update(self):
        hoverd = self.builg.hovered2(self)
        if hoverd and self.active:

            if held_keys["left mouse"] and self.cooking != True:
                self.nowcooking()





class Foundry(Place):
    def __init__(self):
        super().__init__()
        self.recipe = {
            "inp":[["iron",4],
                   ["coal",1]],
            "outp":["cast iron",4]
        }
        self.factory = True
        self.tile.texture = Texture("images/foundrymachine.png")
        #self.tile.scale = 1.2,1.2,
        self.tile.orgin = .5,.5
        #self.tile.color = color.green
        self.furnanim = {
            "idle": self.tile,
            "on":Animation("foundryanim",autoplay=False,loop=True,scale=1,parent=self.tile,z=-4),
        }
        #print(self.furnanim["on"].position,self.furnanim["idle"].position)
        self.furnanim["on"].disable()
        #self.tile.scale = (1,0.5,0.1)
        self.tile.name = "foundry"
        self.nam = "foundry"

        self.natural = False
        self.smeltime = 6
        self.cooking = False
        self.furnanim["idle"].enable()
        self.text = Text("Not Enought",color= color.red,parent=self.tile)
        self.text.position= position=world_position_to_screen_position(Vec2(self.tile.x,self.tile.y))
        self.text.y += 0.2
        print(self.text.position)

        self.builg = buildgrid.hoverch()

        #self.whendest = ondestroydrop.Spawnitems(2,"gem",self)
        #self.tile.add_script(self.whendest)
        #self.furnanim = "idle"





    def cancraft(self,rec):
        for x in rec["inp"]:
            if inv.ITEMS[x[0]] - x[1] >= 0:
                return  True
            else:
                return  False

    def nowcooking(self):
        self.cooking = True


        #self.tile.enable()
        if self.cancraft(self.recipe):
            self.furnanim["on"].enable()
            self.furnanim["on"].start()
            # self.furnanim["idle"].disable()
            print(self.furnanim["on"].position)
            for i in self.recipe["inp"]:
                inv.ITEMS[i[0]] = inv.ITEMS[i[0]] - i[1]
            invoke(self.cook,delay=self.smeltime)


    def cook(self):
        outp = self.recipe["outp"]
        self.furnanim["on"].finish()
        self.furnanim["on"].disable()
        inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]

        self.cooking = False


    def update(self):

        hoverd = self.builg.hovered2(self)
        if hoverd and self.active:
            #print("hovered me")
            if held_keys["left mouse"] and self.cooking != True:
                self.nowcooking()

#"titanium ingot":0,
#    "raw titanium":0

class Arcfurnace(Place):
    def __init__(self):
        super().__init__()
        self.factory = True
        self.recipe = {
            "inp":[["raw titanium",6],
                   ["coal",2]],
            "outp":["titanium ingot",2]
        }

        self.tile.texture = Texture("aniamtion/Arcfurnaceoff.png")
        #self.tile.scale = 1.2,1.2,
        self.tile.orgin = .5,.5
        self.tile.powergen = True
        self.tile.pactive = False
        #self.tile.color = color.green
        self.furnanim = {
            "idle": self.tile,
            "on":Animation("sprite",autoplay=False,loop=True,scale=1,parent=self.tile,z=-4),
        }
        #print(self.furnanim["on"].position,self.furnanim["idle"].position)
        self.furnanim["on"].disable()
        self.furnanim["idle"].enable()
        #self.tile.scale = (1,0.5,0.1)
        self.tile.name = "arc furnace"
        self.nam = "arc furnace"

        self.natural = False
        self.smeltime = 6
        self.cooking = False

        self.text = Text("Not Enought",color= color.red,parent=self.tile)
        self.text.position= position=world_position_to_screen_position(Vec2(self.tile.x,self.tile.y))
        self.text.y += 0.2
        print(self.text.position)

        self.builg = buildgrid.hoverch()

        #self.whendest = ondestroydrop.Spawnitems(2,"gem",self)
        #self.tile.add_script(self.whendest)
        #self.furnanim = "idle"





    def cancraft(self,rec):
        for x in rec["inp"]:
            if inv.ITEMS[x[0]] - x[1] >= 0:
                return  True
            else:
                return  False

    def nowcooking(self):
        self.cooking = True


        #self.tile.enable()
        if self.cancraft(self.recipe):
            self.furnanim["on"].enable()
            self.furnanim["on"].start()
            # self.furnanim["idle"].disable()
            #print(self.furnanim["on"].position)
            for i in self.recipe["inp"]:
                inv.ITEMS[i[0]] = inv.ITEMS[i[0]] - i[1]
            invoke(self.cook,delay=self.smeltime)


    def cook(self):
        outp = self.recipe["outp"]
        self.furnanim["on"].finish()
        self.furnanim["on"].disable()
        inv.ITEMS[outp[0]] = inv.ITEMS[outp[0]] + outp[1]

        self.cooking = False


    def update(self):

        hoverd = self.builg.hovered2(self)
        if hoverd and self.active:
            #print("hovered me")
            #print("check 1",self.tile.pactive)
            if held_keys["left mouse"] and self.cooking != True:
                #print("check 2")
                #print("check 1 sucess")
                if self.tile.pactive:
                    #print("check for power")
                    self.nowcooking()

"""
class Arcfurnace(Foundry):
     def __init__(self):
         self.arcfoundry = Foundry()
         super().__init__()
         self.arcfoundry.recipe = {
             "inp":[["cast iron",6],
                   ["coal",4]],
            "outp":["steel",6]
                        }
         self.arcfoundry.tile.name = "arc furnace"
         self.arcfoundry.nam = "arc furnace"
         self.tile.texture = "animation/Arcfurnaceoff.png"
         self.arcfoundry.furnanim = {
             "idle": self.tile,
             "on": Animation("aniamtion/foudryanim.gif", autoplay=False, loop=True, scale=1, parent=self.tile, z=-4),
         }

"""



