from ursina import *
import inspect
import playerbuilldinginputs
import playermovement as pm
import math
import missilesystems.rocketsilo as rs



class ButtonUi:
    def __init__(self):
        self.button = Button(scale=0.08,position=(-0.2,-0.4),icon="images/remote.png")
        self.gun = Remote()
        self.activ = True
        self.button.on_click = self.active

    def active(self):
        if self.activ:
            self.gun.disable()
            self.activ = False
        else:
            self.gun.enable()
            self.activ = True


class Remote(Entity):
    def __init__(self):
        super().__init__()


    def input(self,key):
        if key == "space":
            print("spacing")
            for r in rs.Rockets:
                if r:
                    r.Launch()
