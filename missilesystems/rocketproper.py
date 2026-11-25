from ursina import *

from alltile.explostion import ExplosionParticle,Trail

class Missile(Entity):
    def __init__(self):
        self.b = Entity()
        super().__init__(parent=self.b)

        self.rocket = Entity(model="quad",scale=1,parent=self.b)
        self.rocket.texture = "topmissile (2).png"

        self.timer = .1
        self.orgtime = self.timer
        self.timera = 0

        self.lifetime = 1
        self.launch = False
    def startit(self):
        self.launch = True
        self.b.animate_y(self.b.y + 10, duration=5, curve=curve.in_sine)
    def launchit(self):
        for i in range(50):
            s = ExplosionParticle(color.orange, lifetime=3, speedi=1, speedf=1.5, position=self.b.position, scale=2)
            s.z = -10.5
        invoke(self.startit,delay=.5)
        invoke(self.destroys,delay=6)
        #destroy(self.b,delay=7)


    def destroys(self):
        self.launch = False
        print("yep")
        destroy(self.b,delay=2)





    def update(self):
            if self.launch:
                trail = ExplosionParticle(color.orange,lifetime=1,speedi=.5,speedf=.8,position=self.rocket.position,scale=1)
                trail.z = .5
                trail.parent = self.b
                self.timer -= time.dt
                if self.timer <= 0:
                    truetrail = Trail(self.b.position)
                    print("trail real")
                    truetrail.z = -9
                    self.timer = self.orgtime
                #truetrail.parent = b
                self.timera += time.dt
                self.b.z = -10
                # Interpolate alpha from starting opacity (1.0) down to hidden (0.0)
                #self.rocket.alpha = lerp(1.0, 0.0, progress)

                #rotation_delta = 20 * time.dt
                #self.rocket.rotation_z += rotation_delta
    #trail.rotation_z += rotation_delta


#camera.position = Vec3(28, 34, -20)




