from ursina import *
import playermovement
import placeobj as pb
import items.basicitem as ib
import tileobject as tb
import wavesystems.waves as waves

class Enemy(Entity):
    def __init__(self,player,pos,spawn):
        self.enemy = Entity(model="cube",z=-3,name="not a part",color=color.white10)#color.white10
        super().__init__(parent=self.enemy)
        self.move = Entity(parent= self.enemy,scale=(.3,.3),rotation=(0,0,180))
        self.animation = Animation("enemy/zombiecat_front.gif",parent= self.move,loop=True,autoplay=True)
        self.spawn = spawn
        self.pos = pos
        self.enemy.collider ="box"
        self.enemy.position = pos
        self.enemy.layer = "enemy"
        self.enemy.health = 50
        self.enemy.dead = False
        self.speed = 4
        self.breakkcool = 10
        self.bs = self.breakkcool
        self.hitcool = 1
        self.coolc = self.hitcool
        self.target = player
        self.kig = ["item","enemy"]
        self.names = ["not a part",""]

    #def summonme(self):
    #    return Enemy(self.target,self.pos)

    def cooli(self):
        if self.coolc >0:
            self.coolc = self.coolc - time.dt
            self.cooli()
            print(self.coolc)
            return True
        else:
            self.coolc = self.hitcool
            return False

    def reactive(self,player,pos):
        self.enemy.enable()
        self.target = player
        self.pos = pos
        self.enemy.position = pos

    def update(self):
        #print(self.enemy.z)

        if self.enemy.health < 0:
            self.enemy.position = 0
            self.spawn.enemyleft -= 1
            if self.enemy in self.spawn.active:
                self.spawn.active.remove(self.enemy)
            self.spawn.deactive.append(self.enemy)
            print("????")
            self.dead = True
            self.enemy.disable()
            self.disable()

            #destroy(self.enemy)
            #destroy(self)


        self.enemy.look_at_2d(self.target)
        to_player = self.target.position - self.enemy.position
        #self.enemy.z = -3
        to_player.z = 0
        dist_to_player = to_player.length()

        #print(self.spawn.active)
        activemove = False

        hits = self.enemy.intersects()

        p = self.enemy.position - self.target.position

        if not self.enemy.intersects(ignore=[ib.item,self.enemy]).hit:
            #self.enemy.look_at_2d(self.target)
            activemove = True
            #self.enemy.add_script(SmoothFollow(target=self.target,speed=self.speed*time.dt,offset = (0,0,-3)))
            if dist_to_player > 0.2:
                move_dir = to_player.normalized()

                # 2. Soft Separation (checked against other active enemies)
                separation = Vec3(0, 0, 0)
                for other in self.spawn.active:
                    if other != self.enemy:
                        if other.dead:
                            return
                        diff = self.enemy.position - other.position
                        diff.z = 0
                        d = diff.length()
                        if 0 < d < 0.8:
                            separation += diff.normalized() * (0.8 - d)
                    # print(dist_to_player)

                # Combine movement and separation forces
                final_dir = (move_dir + separation * 1.5).normalized()

                self.enemy.position += final_dir * self.speed * time.dt
            #print("move pls")
            #

        else:
            activemove = True
            #self.enemy.add_script(SmoothFollow(target=self.target, speed=0.1 * time.dt, offset=(0, 0, -3)))
            if dist_to_player > 0.2:
                move_dir = to_player.normalized()

                # 2. Soft Separation (checked against other active enemies)
                separation = Vec3(0, 0, 0)
                for other in self.spawn.active:
                    if other != self.enemy:
                        if other.dead:
                            return
                        diff = self.enemy.position - other.position
                        diff.z = 0
                        d = diff.length()
                        if 0 < d < 0.8:
                            separation += diff.normalized() * (0.8 - d)
                    # print(dist_to_player)

                # Combine movement and separation forces
                final_dir = (move_dir + separation * 1.5).normalized()

                self.enemy.position += final_dir * self.speed * time.dt
            #print(self.enemy.intersects().entity.name)
            if hasattr(hits.entity,"layer"):
                if hits.entity.layer == "wall":
                    self.enemy.scripts = []
                    if self.bs < 0:
                        self.bs = self.breakkcool
                        hits.entity.health -= 2
                    else:
                        self.bs -= time.dt
            if hasattr(self.enemy.intersects().entity,"layer") and False:

                ig = False

                for x in self.kig:
                    if hits.entity.layer == x:
                        ig=True

                if not ig:
                    self.enemy.scripts = []
                    print("yes")
                #if not self.enemy.intersects().entity.layer == "item":
                  #  self.enemy.scripts = []
                    #print(self.enemy.intersects().entity.layer)

               # elif not self.enemy.intersects().entity.layer == self.enemy.layer:
                   # self.enemy.scripts = []
                    #print(self.enemy.intersects().entity.layer)
            else:
                if hasattr(hits.entity,"natural"):
                    if hits.entity.natural != True:
                        #self.enemy.scripts = []
                        activemove = False
                       # print("nature no")
                        pass
                    else:
                        if not hits.entity.name == "not a part":
                            pass
                            #print(self.enemy.intersects().entity.name)
                           # self.enemy.scripts = []
                          #  print("yesoh")

            if hasattr(hits.entity,"name"):
                if hits.entity.name == "cat":
                    if self.coolc < 0:
                        self.coolc = self.hitcool
                        hits.entity.dam(5)
                        #print(self.enemy.intersects().entity.health)
                    else:
                        self.coolc -= time.dt
                        #self.cooli()
            """if False:
                if dist_to_player > 0.2:
                    move_dir = to_player.normalized()

                    # 2. Soft Separation (checked against other active enemies)
                    separation = Vec3(0, 0, 0)
                    for other in self.spawn.active:
                        if other != self.enemy:
                            if other.dead:
                                return
                            diff = self.enemy.position - other.position
                            diff.z = 0
                            d = diff.length()
                            if 0 < d < 0.8:
                                separation += diff.normalized() * (0.8 - d)
                        # print(dist_to_player)

                    # Combine movement and separation forces
                    final_dir = (move_dir + separation * 1.5).normalized()

                    self.enemy.position += final_dir * self.speed * time.dt"""


            #print(self.enemy.position)











