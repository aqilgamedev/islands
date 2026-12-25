from ursina import *

import buildgrid
from placeobj import Place
import deathstuff.deathscreen as dm

#--Drone Loader--#
class DronePortLoader(Place):
    def __init__(self):
        super().__init__()
        self.mhover = buildgrid.hoverch()
        self.tile.texture = Texture("dronesystem/cargo loader.png")
        self.tile.name = "drone_loader"
        self.nam = "drone_loader"
        self.tile.drposrt = False
        self.natural = False
        self.postocheck = [-1, 1]
        self.neibours = []
        self.items = []
        self.max_storage = 10
        self.neigbours = []
        self.drposrt = False
        self.intial = False
        self.holdtype = ""

        self.indit = Entity(model="cube", scale=1.2, parent=self.tile)



        self.label = Text(
            text=f"{self.holdtype}:{len(self.items)}",
            parent=self.tile,
            position=(0, .8),
            scale=10,
            billboard=True,
            color=color.white,

        )
        self.label.disable()
        invoke(self.heavylogic, delay=1)

    def heavylogic(self):
        if dm.pauseall:
            print("ur job")
            return

        for i in self.neigbours:
            # print(PLACED)
            # print(i)
            pg = buildgrid.Storeplace()


            if not pg.checkiffree(i):
                b = buildgrid.PLACED[i]
                if not b.nam in ["drone_loader","drone_unloader"]:
                    if hasattr(b, "patners"):
                        # print("no vault")
                        # print_on_screen("vault active wrks ")
                        if self.tile.position in b.patners:
                            if b.patners[self.tile.position]:
                                if self.holdtype == "":
                                    if b.items != []:
                                        self.holdtype = b.items[0]
                                if len(b.items) > 0 and len(self.items) <= self.max_storage:
                                    it = b.take(self.tile.position)
                                    # print_on_screen(it)
                                    self.items.append(it)
                                elif len(self.items) >= self.max_storage:
                                    b.imfullsry(self.tile.position)
                        else:
                            b.register(self.tile.position)
                            # print("??")
                    elif hasattr(b, "items"):

                        if len(b.items) > 0 and len(self.items) < self.max_storage:
                            if self.holdtype == "":
                                self.holdtype = b.items[0]
                            it = b.items.pop()
                            self.items.append(it)
                        # print("yep")
        invoke(self.heavylogic,delay=1)
    def intializepos(self):
        pos = (self.tile.x,self.tile.y)
        d = [-1, 1]
        for p in range(2):
            if p == 0:
                for x in d:
                    self.neigbours.append((pos[0] + x, pos[1]))
            elif p == 1:
                for y in d:
                    self.neigbours.append((pos[0], pos[1] + y))
        print(self.neibours)

    def update(self):

        if not self.intial:
            self.intializepos()
            self.intial = True
            #print("checked")

        if self.items == []:
            self.holdtype = ""

        see = self.mhover.hovered2(self)
        self.label.enabled = see
        self.indit.enabled = see




        if see:

            self.label.text = f"{self.holdtype}:{len(self.items)}"




#--Drone Loader--#
class DronePortUnloader(Place):
    def __init__(self):
        super().__init__()

        self.tile.texture = Texture("dronesystem/cargo unloader.png")
        self.tile.name = "drone_unloader"
        self.nam = "drone_unloader"
        self.natural = False

        self.indit = Entity(model="cube",scale=1.2,parent=self.tile)

        self.mhover = buildgrid.hoverch()

        self.postocheck = [-1, 1]
        self.neibours = []
        self.items = []
        self.max_storage = 10
        self.neigbours = []
        self.drposrt = True
        self.tile.drposrt = True
        self.intial = False
        self.holdtype = ""

        self.label = Text(
            text=f"{len(self.items)}",
            parent=self.tile,
            position=(0, .8),
            scale=10,
            billboard=True,
            color=color.white
        )

        invoke(self.logic, delay=1)

    def logic(self):
        if dm.pauseall:
            return
        for i in self.neigbours:
            pg = buildgrid.Storeplace()
            if not pg.checkiffree(i):
                b = buildgrid.PLACED[i]
                if not b.nam in ["drone_loader", "drone_unloader"]:
                    if hasattr(b, "items"):
                        # print("any issue")
                        if self.items != []:
                            # the main func
                            # print("any issue2")
                            i = self.items[0]
                            self.holdtype = i
                            if b.deposited(i):
                                # print("any issue2")

                                self.items.pop()
                                # self.items.append(i)
                            break
                    elif hasattr(b, "inputitems"):
                        if self.items != []:
                            # the main func
                            # print("any issue2")
                            il = self.items[0]
                            self.holdtype = il
                            if b.deposited(il):
                                # print("any issue2")
                                self.items.pop()

        invoke(self.logic,delay=1)

    def intializepos(self):
        pos = (self.tile.x, self.tile.y)
        d = [-1, 1]
        for p in range(2):
            if p == 0:
                for x in d:
                    self.neigbours.append((pos[0] + x, pos[1]))
            elif p == 1:
                for y in d:
                    self.neigbours.append((pos[0], pos[1] + y))
        print(self.neibours)

    def update(self):
        if not self.intial:
            self.intializepos()
            self.intial = True

        see = self.mhover.hovered2(self)
        self.label.enabled = see
        self.indit.enabled = see

        if see:

            self.label.text = f"{self.holdtype}:{len(self.items)}"










#----THE DRONE----#
class TransportDrone(Entity):
    def __init__(self, source, target):
        super().__init__(
            model='quad',
            texture="drone.png",
            color=color.white,
            position=source.tile.position + Vec3(0, 0, -1),
            scale=.5
        )
        self.source = source
        self.target = target
        self.speed = 5
        self.capacity = 5
        self.inventory = []
        self.state = 'FLYING_TO_SOURCE'

    def update(self):
        # Validate target and source still exist
        if not self.source or not self.target:
            destroy(self)
            return

        if self.state == 'FLYING_TO_SOURCE':
            self.move_towards_target(self.source.tile.position, 'LOADING')

        elif self.state == 'LOADING':
            if len(self.source.items) >= self.capacity:
                # Efficiently pop items up to capacity
                for _ in range(self.capacity):
                    if self.source.items:
                        self.inventory.append(self.source.items.pop())

                self.color = color.gold
                self.state = 'FLYING_TO_TARGET'

        elif self.state == 'FLYING_TO_TARGET':
            self.move_towards_target(self.target.tile.position + Vec3(0, 0, -1), 'UNLOADING')

        elif self.state == 'UNLOADING':
            if len(self.target.items) + len(self.inventory) < self.target.max_storage:
                # Fast bulk transfer using C-optimized extend and clear
                self.target.items.extend(self.inventory)
                self.target.holdtype = self.inventory[0]
                self.inventory.clear()

                self.color = color.yellow
                self.state = 'FLYING_TO_SOURCE'

    def move_towards_target(self, destination, next_state):
        direction = destination - self.position

        # Use length_squared (< 0.2 * 0.2) to avoid expensive square root calculations every frame
        if direction.length_squared() < 0.04:
            self.state = next_state
        else:
            self.position += direction.normalized() * self.speed * time.dt