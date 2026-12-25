from ursina import *
import dronesystem.connector as connect

class Wrenchui:
    def __init__(self,buildsystem):
        self.button = Button(scale=0.08,position=(-0.4,-0.4),icon="items/wrench.png")
        self.button.icon.scale = (1.5, 1.5)#,icon="images/remote.png"
        self.indicator = Text(text="Wrench active", position=(-0.28, -.3), scale=1.5, color=color.black)
        self.indicator.disable()
        self.wrench = connect.ConnectDronesPorts()
        self.activ = False
        self.button.on_click = self.active
        self.buildstate = buildsystem


    def load(self,data):
        self.wrench.upgload(data)

    def updater(self):
        #if self.buildstate.currentstate == "build":
        self.activ = False
        self.indicator.enable()
        self.wrench.active = False



    def active(self):
        if self.activ:
            #self.rem.active = False
            self.activ = False
            self.wrench.active = False
            self.indicator.disable()
            self.buildstate.config = False
        else:
            self.buildstate.config = True
            #self.rem.active = True
            self.activ = True
            self.wrench.active = True
            self.indicator.enable()

