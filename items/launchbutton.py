from ursina import *
import inspect
import playerbuilldinginputs
import playermovement as pm
import math
import missilesystems.rocketsilo as rs



class ButtonUi:
    def __init__(self):
        self.button = Button(scale=0.08,position=(-0.25,-0.4))#,icon="images/remote.png"
        self.indicator = Text(text="Missiles Active", position=(-0.28, -.3), scale=1.5, color=color.black)
        self.rem = Remote()
        self.activ = True
        self.button.on_click = self.active
        self.indicator.disable()
    def active(self):
        if self.activ:
            self.rem.active = False
            self.activ = False
            self.indicator.disable()
        else:
            self.rem.active = True
            self.activ = True
            self.indicator.enable()


class Remote(Entity):
    def __init__(self):
        super().__init__()
        self.active = False



    def input(self,key):
        if key == "space":

            if self.active:
                print("spacing")
                for r in rs.Rockets:
                    if r:
                        r.Launch()
