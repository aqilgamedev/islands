from ursina import *
import creategrid
import random
import ast
Nests = {}

#(islanps):{}
"""
{"o,100":[[],[],[]]
}"""
def loadnest(data):
    for k in data:
        land = ast.literal_eval(k)
        Nests[land] = data[k]
        for i in data[k]:
            TNests(i)

def savenest():
    pos = {}
    for i in Nests:
        print(i)
        pos[f"{i}"] = Nests[i]
    return pos

class TNests(Entity):
    def __init__(self,pos):
        super().__init__(model="quad")
        self.posi = pos
        self.position = pos
        self.z = -5
        self.health = 100
        self.texture = "images/nest.png"
        self.scale = 3
        self.name = "nest"
        self.collider = "box"

    def update(self):
        pass
        if self.health <= 0:
            self.killed()
    def killed(self):
        global Nests
        for i in Nests:
            if self.posi in Nests[i]:

                l = Nests[i]
                l.remove(self.posi)
                Nests[i] = l
                print("the true thing",len(l))
        destroy(self)


class EnemyNests(Entity):
    def __init__(self,islands):
        super().__init__()
        self.model = "quad"
        self.islands = islands
        self.usableplaces = {}

        for isl in self.islands:
            posit = self.islands[isl].gridpos
            #print(posit)
            self.usableplaces[isl] = []
            for t in posit:
                if (posit[t].layer == "land"):
                    self.usableplaces[isl].append(t)
        self.nestamountotplace = 2

        self.placenests()
        #print("done?")



    def placenests(self):
        for isl in self.usableplaces:
            l = {}
            s = self.usableplaces[isl]
            p = []
            for c in range(self.nestamountotplace):
                choice = random.choice(s)

                centc = (choice[0]+isl[0],choice[1]+isl[1])
                TNests(centc)
                p.append(centc)

                for y in range(choice[1]-1,choice[1]+3):
                    for x in range(choice[0]-1, choice[0] + 3):
                        cord = (x,y)
                        if cord in s:
                            s.remove(cord)
                        rc = (x+isl[0],y+isl[1])
                        #TNests(rc)
                        #e = Entity(model="quad",scale=1,position=rc,z=-3)
                #s.remove(item)
            print(p)
            Nests[isl] = p
        #print("thing u want sir")
        #print(self.usableplaces)
