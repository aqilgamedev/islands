from direct.gui.DirectGuiGlobals import panel
from ursina import *
import items.allitems as ait
import inventory
import alltile.obj as alob
import buildbutton as bb

recipe = [
{
        "name":'stone furnace',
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
        "name":"box",
        "need":[["brick",2]],
        "info":"strong protective",
        "outp":["box",20]
    },
    {
        "name":"gun turret",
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
    "name":"bench",
        "need":[["wood",2],
                ["stone",1]],
        "info":"Craft bench",
        "outp":["bench",1]
    },
{
    "name":"arc furnace",
        "need":[["cast iron",4],
                ["coal",10]],
        "info":"cast iron + coal",
        "outp":["arc furnace",1]
    },
    {
        "name":"cannon",
        "need":[["cast iron",10],
                ["brick",10]],
        "info":"Powerful but slow firing speed",
        "outp":["cannon",1]
    },
    {
        "name":"radar",
        "need":[["cast iron",10],
                ["brick",10]],
        "info":"Radar lets u spy on the enemy",
        "outp":["radar",1]
    },
    {
        "name":"rocketsilo",
        "need":[["cast iron",40],
                ["brick",10],
                ["titanium ingot",20]],
        "info":"retalitae back with missiles",
        "outp":["rocketsilo",1]
    },
    {
        "name": "alloyfurance",
        "need": [["cast iron", 10],
                 ["brick", 10]],
        "info": "makes the rockets alloy",
        "outp": ["alloyfurance", 1]
    },
    {
        "name": "electrolyser",
        "need": [["cast iron", 10],
                 ["titanium ingot", 10]],
        "info": "fuel maker",
        "outp": ["electrolyser", 1]
    },
    {
        "name": "Guidance",
        "need": [["cast iron", 20],
                 ["titanium ingot", 10],
                 ["brick",1]],
        "info": "war head maker",
        "outp": ["Guidance", 1]
    },
    {
        "name": "drone_loader",
        "need": [["cast iron", 8],
                 ["titanium ingot", 4],
                 ],
        "info": "drone transport loader",
        "outp": ["drone_loader", 2]
    },
{
        "name": "drone_unloader",
        "need": [["cast iron", 8],
                 ["titanium ingot", 4],
                 ],
        "info": "drone transport unloader",
        "outp": ["drone_unloader", 2]
    },
    {
        "name": "vault",
        "need": [["cast iron", 5],
                ],
        "info": "stores items even when game is saved",
        "outp": ["vault", 1]
    },
    {
        "name": "electric miner",
        "need": [["cast iron", 10],
                ["brick",5]],
        "info": "mines stuff with electricity",
        "outp": ["electric miner", 1]
    },
    {
        "name": "bulletrounds",
        "need": [["cast iron", 15],
                ["brick",5]],
        "info": "makes bullets",
        "outp": ["bulletrounds", 1]
    },
{
        "name": "cannonrounds",
        "need": [["cast iron", 30],
                ["brick",10]],
        "info": "cannon rounds maker",
        "outp": ["cannonrounds", 1]
    },
{
        "name": "steamgen",
        "need": [["cast iron", 5],
                ["brick",10]],
        "info": "gen powerr",
        "outp": ["steamgen", 1]
    },



]

recipepic =  {
            'stone furnace': "furnace.png",
             'foundry': "foundrymachine.png",
              "box": "brick",
             'gun turret': "idleturretp.png",
             'stone miner': "stonedrill.png",
             'bench': "craftbench.png",
              "arc furnace": "Arcfurnaceoff.png",
              "cannon":"cannon turr idle.png",
             "radar":"radarspin.png",
             #"missilesilo":"radarspin.png",
             "rocketsilo":"missilesystems/rocketpad/l1_silo_1.png",
             "alloyfurance":"missilesystems/alloy furnace static.png",
             "electrolyser":"missilesystems/electrolyser.png",
             "Guidance":"fuel.png",
             "drone_loader":"dronesystem/cargo loader.png",
             "drone_unloader":"dronesystem/cargo unloader.png",
             "vault":"dronesystem/vault.png",
             "electric miner":"images/full mining drill.png",
             "bulletrounds":"images/ammomakerfiles/bulletmaker.png",
            "cannonrounds":"images/ammomakerfiles/cannonround.png",
            "steamgen":"images/steamgen.png"
             }


class buildui:
    def __init__(self,x,y,amount,icon,parent):
        self.amount = amount
        self.r = Entity(parent=parent,position=(x, y))
        self.my_button = Button(
            icon=icon,  # Replace with your image (e.g., 'my_image.png')
            color=color.white,  # Keep white so the texture isn't tinted
            scale=(0.1, 0.1),  # Button dimensions (width, height)
            position=(0, 0),
            parent=self.r
        )

        # 2. Create a separate Text entity parented to the button



def setipbuild(dic,pos):
    ix = 0
    k =0
    k2 = 0
    k3 = 0
    k4 = 0
    host = Entity(parent=camera.ui,position=pos,scale=1)
    for i in dic:
        if (4 > ix):
             c = buildui((ix * -.12) + 0.1, -0.05, 10,recipepic[i],host)
             c.my_button.on_click = dic[i]
             ix += 1
        elif 4>k:
            c = buildui((k * -.12) + 0.1, 0.08, 10,recipepic[i],host)
            c.my_button.on_click = dic[i]
            k += 1
        elif 4>k2:
            c = buildui((k2 * -.12) + 0.1, -0.20, 10,recipepic[i],host)
            c.my_button.on_click = dic[i]
            k2 += 1
        elif 4>k3:
            c = buildui((k3 * -.12) + 0.1, -0.32, 10,recipepic[i],host)
            c.my_button.on_click = dic[i]
            k3 += 1
        elif 4>k4:
            c = buildui((k4 * -.12) + 0.1, -0.42, 10, recipepic[i], host)
            c.my_button.on_click = dic[i]
            k4 += 1

    return host

"""
bt = buildui(, (ix * -.12) + 0.109444444, 10,icons[i],par)
            bt.my_button.tooltip = Tooltip(i)
            ix += 1
            bt.my_button.on_click = dic[i]

            #print(i)
        else:
            bt = buildui(, (k * -.12) + 0.109444444, 10,icons[i],par)
            """

class CraftingUi(Entity):
    def __init__(self):

        self.button_dict = {}
        self.create_recipe()
        self.panel = Entity(model="quad",parent=camera.ui,color=color.black66)
        self.panel.scale  = (1,.8)
        self.table = setipbuild(self.button_dict,(-0.1, .2, 0))
        self.prev = []
       # self.wp = WindowPanel(
            #scale=,
        #popup=False,
        #)
       # self.wp.y = 0.2
        #self.wp.x = 0.5
        self.prevs = True

        super().__init__()

        """
        ButtonList(self.button_dict,font='VeraMono.ttf', button_height=1.5, popup=0,
                clear_selected_on_enable=False,
                scale= (1,1),
                position=(-.4, 0.31111112, 0),
                                )"""



    def setcraft(self,*args):
        rec = recipe[args[0]]
        if self.cancraft(rec):
            for x in rec["need"]:
                if inventory.ITEMS[x[0]] - x[1] > 0:
                    inventory.ITEMS[x[0]] = inventory.ITEMS[x[0]] - x[1]
                    if rec["outp"][0] in bb.blocks:
                        blocks = bb.blocks
                        blocks[rec["outp"][0]] += rec["outp"][1]
                        bb.blocks = blocks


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
                point = inventory.ITEMS[x[0]] - x[1]
                inventory.ITEMS[x[0]] = point
                #i don't know a ood name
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
        check = False
        for x in rec["need"]:
            if inventory.ITEMS[x[0]] - x[1] >= 0:
                check = True
            else:
                return  False

        return check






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