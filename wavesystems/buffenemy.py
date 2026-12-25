from ursina import *
import playermovement
import placeobj as pb
import items.basicitem as ib
import tileobject as tb
import wavesystems.waves as waves
import creategrid

class BuffEnemy(Entity):
    def __init__(self,player,pos,spawn):

        self.enemy = Entity(model="cube",color=color.red,z=-3,name="buffdude")
        super().__init__(parent=self.enemy)
        self.spawn = spawn
        self.pos = pos
        self.enemy.collider ="box"
        self.enemy.position = pos
        self.enemy.layer = "enemy"
        self.enemy.health = 200
        self.enemy.dead = False
        self.breakkcool = 10
        self.damagecool = 10
        self.damcurr = self.damagecool
        self.hitcool = 1
        self.coolc = time.thread_time()
        self.target = player
        self.kig = ["item","enemy"]
        self.names = ["not a part",""]

    def summonme(self):
        return BuffEnemy(self.target,self.pos)

    def cooli(self):
        if self.coolc >0:
            self.coolc = self.coolc - time.dt
            self.cooli()

            print(self.coolc)
            return True
        else:
            self.coolc = self.hitcool
            return False

    def update(self):
        #print(self.enemy.z)

        self.enemy.z = -3
        hits = self.enemy.intersects()
        if self.enemy.health < 0:
            self.spawn.enemyleft -= 1
            destroy(self.enemy)
            destroy(self)
            self.dead = True

        if not self.enemy.intersects(ignore=[ib.item,self.enemy]).hit:
            #self.enemy.look_at_2d(self.target)

            self.enemy.add_script(SmoothFollow(target=self.target,speed=0.1*time.dt,offset = (0,0,-3)))
            #print("move pls")
            #
            if self.enemy.health <0:
                destroy(self.enemy)
                destroy(self)
        else:
            self.enemy.add_script(SmoothFollow(target=self.target, speed=0.1 * time.dt, offset=(0, 0, -3)))
            #print(self.enemy.intersects().entity.name)
            if hasattr(self.enemy.intersects().entity,"layer"):
                if hits.entity.layer == "wall":
                    self.enemy.scripts = []
                    if self.breakkcool > 0:
                        self.breakkcool = self.hitcool
                        hits.entity.health -= 5
                    else:
                        self.breakkcool -= time.dt
            if hasattr(self.enemy.intersects().entity,"layer") and False:

                ig = False

                for x in self.kig:
                    if self.enemy.intersects().entity.layer == x:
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
                if hasattr(self.enemy.intersects().entity,"natural"):
                    if self.enemy.intersects().entity.natural != True:
                        #self.enemy.scripts = []
                       # print("nature no")
                        pass
                    else:
                        if not self.enemy.intersects().entity.name == "not a part":
                            pass
                            #print(self.enemy.intersects().entity.name)
                           # self.enemy.scripts = []
                          #  print("yesoh")




            if self.enemy.intersects().entity.name == "cat":
                if self.damcurr > 0:
                    self.damcurr = self.damagecool
                    #hits.entity.health -= 10
                    self.enemy.intersects().entity.dam(10)
                    print(self.enemy.intersects().entity.health)
                    self.coolc = time.thread_time()
                else:
                    self.damcurr -= time.dt
                #if time.thread_time() - self.coolc> self.hitcool:

                    #self.cooli()
            #print(self.enemy.position)