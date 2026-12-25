from ursina import *
from ursina.ursinastuff import invoke


BIG_SIZE, BIG_LIFE, BIG_GAP = .5, 5.2, 1

from missilesystems.rocketvfx import explosion, Smoke, burst,plume


class rocketw(Entity):
    def __init__(self):
        self.b = Entity()
        super().__init__(parent=self.b)
        #self.b.y = 0
        self.b.z = -5
        self.rocketstag1 = Entity(model="quad", scale=1, parent=self.b,y=.5,collider="box")
        self.rocketstag2 = Entity(model="quad", scale=1, parent=self.b,y=.5)
        self.rocketstag2.collider = SphereCollider(self.rocketstag2,radius=2)


        self.rocketstag1.texture=Texture("missilesystems/rocket/l0_rocket_1.png")
        self.rocketstag2.texture="missilesystems/rocket/l1_rocket_1.png"

        self.target = None

        self.timer = .01
        self.orgtime = self.timer
        self.timera = 0
        self.speed = 3.5
        self.lifetime = 1
        self.launch = False
        self.b.last_pos = self.b.position
        self.b.last_pos_big = self.b.position
        self.lnav = False

        self.sm = Smoke(n=400)


    def startit(self):

        self.b.animate_y(self.b.y + 15.5, duration=3, curve=curve.in_sine)
        self.launch = True
        self.b.animate_z(-5, duration=2)
        invoke(self.relanav,delay=1.8)

    def relanav(self):
        self.lnav = True

        #stage time
        invoke(self.offgas,delay=15.4)
        invoke(self.seperatstage,delay=16)

    def offgas(self):
        self.launch = False

    def lockinturn(self):
        self.b.position += self.b.up * self.speed * time.dt
        #self.b.rotation_z += held_keys['d'] * 100 * time.dt*self.speed
        #self.b.rotation_z -= held_keys['a'] * 100 * time.dt*self.speed
        to_target = (self.target.position - self.b.position)
        to_target.z = 0

        if to_target.length() > 0.01:
            to_target = to_target.normalized()

            # 2D cross product between rocket's 'up' vector and target direction
            # Note: In Ursina 2D, positive rotation_z turns clockwise, negative turns counter-clockwise
            turn_dir = (self.b.up.x * to_target.y) - (self.b.up.y * to_target.x)

            # 3. Rotate using the same speed structure as your held_keys lines
            urn_dir = (self.b.up.x * to_target.y) - (self.b.up.y * to_target.x)

            # Proportional turning: Multiplied by turn_dir so it slows down near the target
            steering_sensitivity = 400  # Adjust this to make it turn faster or slower
            self.b.rotation_z -= turn_dir * steering_sensitivity * time.dt

    def seperatstage(self):

        posp = self.rocketstag1.world_position
        rot = self.rocketstag1.world_rotation
        self.rocketstag1.parent =scene
        self.rocketstag1.world_position = posp
        self.rocketstag1.world_rotation = rot
        self.rocketstag1.animate_scale(.5,duration=.2)
        #self.rocketstag1.animate_rotation_z(self.rocketstag1.rotation_z + 360*2, duration=.5, loop=True)


        invoke(self.stexpl,delay=1.5)


    def stexpl(self):
        posp = self.rocketstag1.world_position
        explosion(self.sm, posp[0], posp[1], size=.1, sparks=1,z=-10.5)
        destroy(self.rocketstag1, delay=2)
    def stage2nav(self):

        if distance_2d(self.b.position.xy,self.target.position.xy)>=3:
            self.b.position += self.b.up * self.speed * time.dt
        elif  distance_2d(self.b.position.xy,self.target.position.xy)>=1.5:
            if self.rocketstag2.scale>.5:
                self.rocketstag2.scale -= Vec3(.5 * time.dt)
            #print("kk")
            #self.rocketstag2.animate_scale(.5, duration=2)
            self.b.position += self.b.up * self.speed * time.dt
        else:

            hit = self.rocketstag2.intersects()
            if hit.hit:
                for es in hit.entities:
                    if hasattr(es,"name"):
                        if es.name == "nest":
                            es.health -= 100
            posp = self.rocketstag2.world_position
            rot = self.rocketstag2.world_rotation
            sc = self.rocketstag2.world_scale
            explosion(self.sm,posp[0],posp[1],z=-10.5)
            self.rocketstag2.parent = scene
            self.rocketstag2.world_position = posp
            self.rocketstag2.world_rotation = rot
            self.rocketstag2.world_scale = sc
            #print("??")
            #self.rocketstag2.animate_scale(.5, duration=2)
            self.lnav = False
            destroy(self.target,.5)
            self.explode()
            destroy(self.rocketstag2,delay=1)
            destroy(self.b,delay=2)


        to_target = (self.target.position - self.b.position)
        to_target.z = 0

        if to_target.length() > 0.01:
            to_target = to_target.normalized()

            # 2D cross product between rocket's 'up' vector and target direction
            # Note: In Ursina 2D, positive rotation_z turns clockwise, negative turns counter-clockwise
            turn_dir = (self.b.up.x * to_target.y) - (self.b.up.y * to_target.x)

            # 3. Rotate using the same speed structure as your held_keys lines
            urn_dir = (self.b.up.x * to_target.y) - (self.b.up.y * to_target.x)

            # Proportional turning: Multiplied by turn_dir so it slows down near the target
            steering_sensitivity = 400  # Adjust this to make it turn faster or slower
            self.b.rotation_z -= turn_dir * steering_sensitivity * time.dt

    def explode(self):
        # print(self.intersects())
        if hasattr(self.intersects().entity, "name"):
            if self.intersects().entity.name == "nest":
                nest = self.intersects().entity
                nest.health -= 100
    def setarget(self,targett):
        self.target = targett

    def launchit(self):

        #betterexplode(self.b.position)
        burst(self.sm, self.b.position.x, self.b.position.y, 2, grow=(0.5, .8),life=(2,5.5),speed=(2,4),z=-10.5)
        #plume(self.sm,self.b.position.x, self.b.position.y,)

        invoke(self.startit,delay=1)
        #invoke(self.destroys,delay=6)
        #destroy(self.b,delay=7)


    def destroys(self):
        self.launch = False
        print("yep")
        destroy(self.b,delay=2)

    def leave_trail(self,rocket):
        a, b = rocket.last_pos, rocket.position
        steps = max(1, int(distance(a, b) / .1))  # one puff every .15 units of travel
        for i in range(steps):
            p = Entity(model='quad', texture='radial_gradient',
                       position=lerp(a, b, (i + 1) / steps), scale=.4, color=color.orange)
            p.animate_scale(0, .6)  # shrink away
            p.animate_color(color.clear, .6)  # fade out
            destroy(p, delay=.6)
        rocket.last_pos = Vec3(*b)

    def leave_big_trail(self,rocket):
        a, b = rocket.last_pos_big, rocket.position
        steps = max(1, int(distance(a, b) / BIG_GAP))
        for i in range(steps):
            p = Entity(model='quad', texture='radial_gradient', position=lerp(a, b, (i + 1) / steps),
                       scale=BIG_SIZE, color=color.gray)
            p.animate_scale(BIG_SIZE * 3.5, BIG_LIFE)
            p.animate_color(color.rgba(.4, .4, .4, 0), BIG_LIFE)

            destroy(p, delay=BIG_LIFE)
        rocket.last_pos_big = Vec3(*b)

    def update(self):

        if self.launch:
            if self.lnav:
                self.lockinturn()
            #trail = ExplosionParticle(color.orange, lifetime=1, speedi=.5, speedf=.8, position=self.rocket.position,scale=1)
            #trail.z = .5
            #trail.parent = self.b
            self.timer -= time.dt
            if self.timer <= 0:
                # truetrail = Trail(self.b.position)
                # truetrail.parent = self.b
                self.leave_trail(self.b)
                self.leave_big_trail(self.b)
                # truetrail.z =-9
                timer = self.orgtime
            # truetrail.parent = b
            self.timera += time.dt
            #self.b.z = -10
        else:

            if self.lnav:
                if self.rocketstag1:
                    self.rocketstag1.rotation_z += 50 * time.dt
                    if self.rocketstag1.scale > .5:
                        self.rocketstag1.scale -= Vec3(.5 * time.dt)
                self.stage2nav()
        dt = min(time.dt, 1 / 30)
        self.sm.update(dt)