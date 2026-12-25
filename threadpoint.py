
from ursina import *
from ursina.ursinastuff import invoke

from creategrid import *
import threading
import queue
import json
import savestuff
#threading is a process of doing a job at the back of main loop

World = None
gmain = None
def load():
    global World,gmain
    enmislands = {}
    with open("data.json","r") as wrie:
        lis = json.load(wrie)
        #print(type(dic))
        #print(dic)
        for l in lis:
            dic = ast.literal_eval(l)
            pos = dic.pop("main")
            print(pos)

            g = GridMaker(pos)

            g.creatgrid()
            g.colorit(dic)
            g.makingofrealmap()




            if pos == (0,0):
                #make the stuff for centre isalnd
                import loadworld
                World = loadworld.LoadWorld(g)
                gmain = g
                #World = createworldmain.createworld(g)
                print("succes")
                sidpos = [(1,1),(-1,-1),(-1,1),(1,-1)]
                for i in sidpos:
                    sidemesh = Entity(model="quad",color=color.blue,collider="box",scale=100,origin=(-0.5, -0.5))
                    sidemesh.position = (i[0]*100,i[1]*100)


            """else:
                enmislands[pos] = g

            print(enmislands)
            if len(enmislands) >= 4:
                import wavesystems.enemynests as nests
                nests.EnemyNests(enmislands)"""





loaded = []



def save():
    updated = []
    if loaded != []:
        with open("data.json","w") as wrie:
                json.dump(loaded,wrie,indent=4)

    if World != None:
        save = savestuff.Save(World)




class NoiseThreading(Entity):
    def  __init__(self):
        super().__init__()
        self.main = None
        self.qeue = queue.Queue()
        self.done = False
        self.t = threading.Thread(target=self.createnoise,args=((0,0),), daemon=True)
        self.t.start()
        self.enmislands = {}
        self.bg = Panel(
    parent = camera.ui,
    scale = (4,4),
    alpha = 1,
    color = color.black,
    enabled=True)
        self.loading = Animation(
        parent = self.bg,                                   # this is important for the animation to load in the 2D space
        name = 'mainmenu/textures/loading2.gif',
        loop = True,
        autoplay = True,
        frame_times = None,
        origin=(-3.65, 1.8, 2),
            # position = (.67, -.37),
        scale=.05,
        enabled = True,
            )
        v = [-1,1]
        for i in v:
            pos = (0,i*100)
            m = threading.Thread(target=self.createnoise,args=(pos,), daemon=True)
            m.start()

        for i in v:
            pos = (i*100,0)
            m = threading.Thread(target=self.createnoise,args=(pos,), daemon=True)
            m.start()
        self.threadsdone = 0

        self.world = None






    def createnoise(self,posi):
        print("started")
        n = NoiseMakker()
        seed = random.choice(n.seeds)
        map = n.getnoise(seed)
        time.sleep(.1)
        self.threadsdone += 1
        self.qeue.put([posi,map])




    def update(self):
        #print("help")
        #print(self.qeue.empty())
        #print(self.done)

        if( not self.qeue.empty() and self.done != True):
            #print("something")
            mapi = self.qeue.get()
            #print(mapi[1])

            #gridsaver
            g = GridMaker(mapi[0])
            dicel = {"main": mapi[0], **mapi[1]}
            loaded.append(f"{dicel}")
            #gridmaker

            g.creatgrid()
            g.colorit(mapi[1])
            g.makingofrealmap()
            if mapi[0] == (0,0):
                self.main = g
                self.bg.enabled = False
                self.loading.enabled = False
                invoke(self.startitwworld,delay=4)
            else:
                self.enmislands[mapi[0]] = g
            print(self.enmislands)
            if len(self.enmislands) >= 4:
                import wavesystems.enemynests as nests
                nests.EnemyNests(self.enmislands)

            if self.threadsdone <= 0:
                self.done = True

            self.threadsdone -=1


    def startitwworld(self):
        global World
        import createworldmain
        World = createworldmain.createworld(self.main)
        #print(World)
        #print("succes")

