from ursina import *
import playermovement
import placeobj as pb
import items.basicitem as ib
import tileobject as tb
import wavesystems.waves as waves
import creategrid


class Enemy(Entity):
    def __init__(self,player,pos,spawn):
        self.enemy = Entity(model="cube",z=-3,name="not a part",color=color.white10,orgg=self)#color.white10
        super().__init__(parent=self.enemy)
        self.move = Entity(parent= self.enemy,scale=(.3,.3),rotation=(0,0,180))
        self.animation = Animation("zomcat",parent= self.move,loop=True,autoplay=True)
        #self.animation.disable()
        self.enemy.visible = False
        self.spawn = spawn
        self.pos = pos
        self.enemy.scale = 1
        self.enemy.collider =BoxCollider(self.enemy, center=Vec3(0, 0, 0), size=Vec3(3, 3, 3))
        self.enemy.position = pos
        self.enemy.layer = "enemy"
        self.enemy.health = 50
        self.enemy.dead = False
        self.speed = 8
        self.breakkcool = 2
        self.bs = self.breakkcool
        self.hitcool = 1
        self.coolc = self.hitcool
        self.target = player
        self.kig = ["item","enemy"]
        self.names = ["not a part",""]
        self.activemove = True

    #def summonme(self):
    #    return Enemy(self.target,self.pos)

    def cooli(self):
        if self.coolc >0:
            self.coolc = self.coolc - time.dt
            self.cooli()
            #print(self.coolc)
            return True
        else:
            self.coolc = self.hitcool
            return False

    def reactive(self,player,pos):
        self.enemy.enable()
        self.enable()
        self.target = player
        self.pos = pos
        self.enemy.position = (pos[0],pos[1]) + (-3,)
        print(pos)
        self.dead = False
        self.enemy.health  = 50
        self.enemy.position.z =-3
        self.speed = 9
        #self.animation.disable()
        return self.enemy

    def damged(self):

        self.enemy.color = color.red
        invoke(self.damagn,delay=.8)


            #print(self.enemy.position)

    def damagn(self):
        self.enemy.color = color.white10



    def update(self):
        pos = (int(self.enemy.x),int(self.enemy.y))
        if pos[0]<100 and pos[1]<100:
            self.enemy.visible = True
            #self.animation.enabled()
            self.speed = 4

        if self.enemy.health <= 0:
            self.enemy.position = 0
            self.spawn.enemyleft -= 1
            if self.enemy in self.spawn.active:
                self.spawn.active.remove(self.enemy)
            self.spawn.deactive.append(self)
            # print("????")
            self.dead = True
            self.enemy.disable()
            self.disable()
            # destroy(self.enemy)
            # destroy(self)
            #self.animation.disable()
        hits = self.enemy.intersects(ignore=[ib.item, self.enemy])


        #--Wall stop--#
        if hits.hit:
            if hasattr(hits.entity, "layer"):
                if hits.entity.layer == "wall":
                    self.enemy.scripts = []
                    self.activemove = False
                    #print("wall found")
                    if self.bs < 0:
                        #print(":active trying")
                        self.bs = self.breakkcool
                        hits.entity.health -= 2
                    else:
                        self.bs -= time.dt
                else:
                    self.moveenemy()
            else:
                self.moveenemy()

            if hasattr(hits.entity, "name"):
                if hits.entity.name == "cat":
                    if self.coolc < 0:
                        self.coolc = self.hitcool
                        hits.entity.dam(5)
                        # print(self.enemy.intersects().entity.health)
                    else:
                        self.coolc -= time.dt
                        # self.cooli()

        else:
            self.moveenemy()




    def moveenemy(self):
        self.enemy.look_at_2d(self.target)
        to_player = self.target.position - self.enemy.position
        # self.enemy.z = -3
        to_player.z = 0
        dist_to_player = to_player.length()

        # print(self.spawn.active)

        #p = self.enemy.position - self.target.position

        if dist_to_player > 0.2:
            move_dir = to_player.normalized()

            # 2. Soft Separation (checked against other active enemies)
            separation = Vec3(0, 0, 0)
            for other in self.spawn.active:
                if other != self.enemy:
                    if other.dead:
                        continue
                    diff = self.enemy.position - other.position
                    diff.z = 0
                    d = diff.length()
                    if 0 < d < 0.8:
                        separation += diff.normalized() * (0.8 - d)
                # print(dist_to_player)

            # Combine movement and separation forces
            final_dir = (move_dir + separation * 1.5).normalized()

            self.enemy.position += final_dir * self.speed * time.dt

