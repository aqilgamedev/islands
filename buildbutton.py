from ursina import *
import alltile.obj
import playerbuilldinginputs as pib
import items.allitems
blocks = {

"bench": 1,
        "stone furnace": 0,
        "foundry": 0,
        "stone miner": 0,
        "electric miner": 0,
        "arc furnace": 0,
        "box": 0,
        "gun turret": 0,
        "cannon": 0,
        "radar": 0,
        "rocketsilo": 0,
        "alloyfurance": 0,
        "electrolyser": 0,
        "Guidance": 0,
        "drone_loader": 0,
        "drone_unloader": 0,
        "vault": 0,
         "bulletrounds":0,
        "steamgen":0,
        "cannonrounds":0



}

def adds(key,am):
    global blocks
    blocks[key] += am

def blocksload(data):
    global blocks
    blocks = data
    #print(data)

icons = {    'stone furnace': "furnace.png",
             'foundry': "foundrymachine.png",
              "box": "brick",
             'gun turret': "idleturretp.png",
             'stone miner': "stonedrill.png",
             'bench': "craftbench.png",
              "arc furnace": "Arcfurnaceoff.png",
              "cannon":"cannon turr idle.png",
             "radar":"radarspin.png",
             "missilesilo":"radarspin.png",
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

turrets = {
    #"gun":10,
   # "cannon":1,

}

class Building(Entity):
    def __init__(self,grid,parent):

        self.t = []
        for m in range(0,3):
            en = Entity(parent=parent)
            self.t.append(en)

        self.buttons_dic = {}
        self.turr_dic = {}

        self.setup()
        self.bt = []
        t = 0
        tempd = {}

        for i in blocks:
            t += 1
            if t != 8:
                tempd[i] = blocks[i]
            else:
                print(t)
                t = 0
                self.bt.append(tempd)
                tempd = {}
                tempd[i] = blocks[i]

        print(tempd)

        self.bt.append(tempd)
        print(self.bt)

        #dic,par,blockss
        #dic - func
        #par - parent
        #blocks dic
        for i in range(len(self.t)):
            self.mains = setupbuild(self.buttons_dic,self.t[i],self.bt[i])


        button_dict = {}
        for i in range(len(self.bt)):
            button_dict[f'Tab {i}'] = Func(self.tabs, i)

        bl = ButtonList(button_dict, font='VeraMono.ttf', button_height=1.5, popup=0, clear_selected_on_enable=False,
                        width=0.1,parent=parent)
        bl.position = (0.4152778, 0.108333334)


        #self.mains = ButtonList(self.buttons_dic, font='VeraMono.ttf', button_height=1.5, popup=0,
         #                  clear_selected_on_enable=False,
          #                 scale=(1, 1))
        for i in self.t[1:]:
            i.disable()
        self.builder = pib.Seeinputs(grid)
        self.selected = Text(text="",position=(0.3,-.12),color=color.black)
        #self.selectbuildset = ButtonGroup(('main', 'turrets',), origin=(-.5, 0), position=(0.3, -.18))
        #self.selectbuildset.on_value_changed = self.onvchange
        self.currents = "box"
        #self.turr.disable()
        #self.main = {}
        #self.turr = {}

        self.icon = Button(icon="brick", scale=.1, position=(0.5694444, -0.3888889, 0),parent=parent)
        self.amonut = Text(position=(0.64472224, -0.3888889, 0), text="x10", scale=2,parent=parent)

        #self.mains.x = 0.3
        #self.mains.y = -.2

        #self.turr.x = 0.3
        #self.turr.y = -.2
        super().__init__()

    #no need
    """
    def onvchange(self):
        val = self.selectbuildset.value
        print(val)
        if (val == "main"):
           # self.currents = "main"
            self.mains.enable()
        else:
          #  self.currents = "main"
            self.mains.disable()
    """


    def tabs(self,id):
        for k in range(len(self.t)):
            if id == k:
                self.t[k].enabled = True
            else:
                self.t[k].enabled = False


    def setup(self):
        for i in blocks:
            self.buttons_dic[f"{i}"] = Func(self.building, i)
           # self.main[i] = Text(f"{blocks[i]}",position=())


    def update(self):
        self.change()


    def change(self):
        if self.currents in blocks:
            self.icon.icon = icons[self.currents]
            self.amonut.text = f"x{blocks[self.currents]}"
            #self.selected.text = f"{self.currents}x{blocks[self.currents]}"




    def building(self,name):
        #block = blocks[name]
        #blocks[name] = block
        self.currents = name
        print(self.currents)
        self.builder.setbuildstate(name)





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
        self.button_text = Text(
            text='20',
            parent=self.my_button,  # Attaches text directly to the button
            position=(.5, 0.4),  # Relative offset (-0.5 to 0.5 within the button)
            origin=(-0.8, 0),  # Aligns text origin to its left edge
            scale=0,  # Text scale relative to the parent button
            color=color.white,
            size=.5# Adjust for visibility against your image
          )


def setupbuild(dic,par,blockss):
    k = 0
    ix = 0
    for i in blockss:
        if (4 > ix):
            bt = buildui(0.59583336, (ix * -.12) + 0.109444444, 10,icons[i],par)
            bt.my_button.tooltip = Tooltip(i)
            ix += 1
            bt.my_button.on_click = dic[i]

            #print(i)
        else:
            bt = buildui(0.74944445, (k * -.12) + 0.109444444, 10,icons[i],par)
            bt.my_button.tooltip = Tooltip(i)
            #print(k)
            bt.my_button.on_click = dic[i]
            k += 1
