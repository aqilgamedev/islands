from direct.gui.DirectGuiGlobals import panel
from ursina import *
import items.allitems as ait
import inventory
import alltile.obj as alob
import buildbutton as bb

recipe = [
{
        "name":"furnace",
        "info":" 2 stone and 1 coal -> 2 brick",
        "need":[["stone",4],
                ["wood",1]],
        "outp":["stone furnace",1]
    },
    {
        "name":"foundry",
        "need":[["brick",4],
                ["iron",4]],
        "info":" 4 iron and 1 coal -> 4 brick",
        "outp":["foundry",1]
    },
{
        "name":"wall",
        "need":[["brick",2]],
        "info":"strong protective",
        "outp":["box",20]
    },
    {
        "name":"turret",
        "need":[["brick",2],
                ["cast iron",2]],
        "info":"strong power",
        "outp":["gun turret",1]
    },
    {
        "name":"stone miner",
        "need":[["brick",2],
                ["cast iron",1]],
        "info":"mines stone",
        "outp":["stone miner",1]
    },
    {
    "name":"Craftbench",
        "need":[["wood",2],
                ["stone",1]],
        "info":"Craft bench",
        "outp":["bench",1]
    },
{
    "name":"Arc furnace",
        "need":[["cast iron",4],
                ["stone",10]],
        "info":"makes steel",
        "outp":["arc furnace",1]
    },
    {
        "name":"Cannon",
        "need":[["steel",10],
                ["brick",10]],
        "info":"Powerful but slow firing speed",
        "outp":["cannon",1]
    }
]

recipepic =  {'furnace': "furnace.png",
             'foundry': "foundrymachine.png",
             'wall': "brick",
             'turret': "idleturretp.png",
             'stone miner': "stonedrill.png",
             'Craftbench': "craftbench.png",
              "Arc furnace": "Arcfurnaceoff.png",
              "Cannon":"cannon turr idle.png"
             }




class CraftingUi(Entity):
    def __init__(self):

        self.button_dict = {}
        self.create_recipe()
        self.panel = Entity(model="quad",parent=camera.ui,color=color.black66)
        self.panel.scale  = (1,.8)
        self.table = ButtonList(self.button_dict,font='VeraMono.ttf', button_height=1.5, popup=0,
                clear_selected_on_enable=False,
                scale= (1,1),
                position=(-.4, 0.31111112, 0),
                                )
        self.prev = []
       # self.wp = WindowPanel(
            #scale=,
        #popup=False,
        #)
       # self.wp.y = 0.2
        #self.wp.x = 0.5
        self.prevs = True

        super().__init__()



    def setcraft(self,*args):
        rec = recipe[args[0]]
        if self.cancraft(rec):
            for x in rec["need"]:
                if inventory.ITEMS[x[0]] - x[1] > 0:
                    inventory.ITEMS[x[0]] = inventory.ITEMS[x[0]] - x[1]
                    if rec["outp"][0] in bb.blocks:
                        blocks = bb.blocks
                    else:
                        blocks = bb.turrets
                    blocks[rec["outp"][0]] += rec["outp"][1]
            #inventory.addtoamount(rec["outp"][0],rec["outp"][1])

            #self.prev.pop()
            #self.wp.content = tuple(self.prev)
            #self.wp.layout()
            self.prevs = True
        else:

            #if self.prevs:


            self.prevs = False

    def setcraftbuilding(self,*args):
        rec = recipe[args[0]]
        if self.cancraft(rec):
            for x in rec["need"]:
                inventory.ITEMS[x[0]] = inventory.ITEMS[x[0]] - x[1]
            #inventory.addtoamount(rec["outp"][0],rec["outp"][1])
            #self.prev.pop()
           # self.wp.content = tuple(self.prev)
          #  self.wp.layout()
            self.prevs = True
        else:
            #if self.prevs:
                #textt = Text("Not enought")
                #self.wp.content = self.wp.content + (textt,)
                #self.prev.append(textt)
                #self.wp.layout()
            self.prevs = False


    def cancraft(self,rec):
        for x in rec["need"]:
            if inventory.ITEMS[x[0]] - x[1] >= 0:
                return  True
            else:
                return  False





    def setrecipe(self,index):
        reci = recipe[index]
        need = reci["need"]
        outp = reci["outp"]
        for i in self.prev:
            destroy(i)
        self.prev.clear()
        outpt = Button(icon=recipepic[reci["name"]],position=Vec3(0.29583331, 0.17555556, 0),scale=.2,disabled=True,color=color.black66)
        outpt.tooltip = Tooltip(reci["info"])
        conten = ()
        self.prev.append(outpt)
        offset = 0
        for i in need:
            it = Button(icon=ait.ItemTexture[i[0]],position=(0.23083333+offset, 0.04, 0),scale=0.06)
            it.tooltip = Tooltip(f"x{i[1]}")
            offset += 0.07
            #conten += it,
            self.prev.append(it)
        craft = Button(text="Craft", pressed_color=color.blue,scale=(0.2,0.04),y=self.prev[-1].position.y - 0.07,x=.29583331)
        #if outp[0] in alob.AllPlace:
        craft.on_click  = Func(self.setcraft,index,)
        #else:
            #craft.on_click = Func(self.setcraftbuilding, index, )
        conten += craft,
        self.prev.append(craft)
        #self.wp.title = recipe[index]["name"]
        #self.wp.content = conten
        #self.wp.layout()
        self.prevs = True

    def openui(self):
        self.table.enable()
        self.panel.enable()
        for i in self.prev:
            i.enable()
        #self.wp.enable()


    def closeui(self):
        self.table.disable()
        self.panel.disable()
        for i in self.prev:
            i.disable()
        #self.wp.disable()

    def create_recipe(self):
        for i in range(0, len(recipe)):
            #print(recipe[i]["name"])
            self.button_dict[recipe[i]["name"]] = Func(self.setrecipe, i)