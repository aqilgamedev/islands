from ursina import *


class TheCycle(Entity):
    def __init__(self):
        self.sky_overlay = Entity(
            parent=camera.ui,
            model='quad',
            scale=(2, 2),
            color=color.black,
            alpha=0.80
        )
        super().__init__()
        self.cycle_duration = 100 #100
        self.day_time = 0
        self.dayspassed = 0
        self.state = ""

    def save(self):
        return [self.day_time,self.dayspassed]

    def load(self,lis):
        self.day_time = lis[0]
        self.dayspassed = lis[1]

    def update(self):
        hc = self.cycle_duration / 2
        t = 0
        self.day_time += time.dt
        if self.day_time >= self.cycle_duration:
            self.day_time = 0.0

        # print(day_time)
        if (self.day_time < hc - 3):
            t = 0
            self.sky_overlay.alpha = 0
            self.state = "day"
        elif (self.day_time < hc - 1):
            self.sky_overlay.alpha = lerp(0, .8, .5)

            #print(self.state)
        elif (self.day_time < (hc*2)-5):
            self.sky_overlay.alpha = 0.8
            self.state = "night"
        else:
            self.sky_overlay.alpha = lerp(0.8, 0, .5)
            self.state = "day"