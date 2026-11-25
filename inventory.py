from ursina import *
from ursina.prefabs.health_bar import HealthBar

ITEMS = {
    "wood":0,
    "stone":0,
    "iron":0,
    "coal":0,
    "cast iron":0,
    "brick":0,
    "titanium ingot":0,
    "raw titanium":0
}

Texture = {
    "wood":"images/logs.png",
    "stone":"images/sandstvein (3).png",
    "iron":"images/ironvein (2).png",
    "coal":"images/coal.png",
    "cast iron":"images/castiron.png",
    "brick":"images/bricki.png",
    "steel":"steel.png",
    "titanium ingot":"titanium/titanium_ingot.png",
    "raw titanium":"titanium/titanium_i.png"

}

GRIDPOS = []

class Inventory(Entity):
    _instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Inventory,cls).__new__(cls)
            # You might want to call __init__ manually or handle initialization logic here
        return cls._instance

    def __init__(self, width=5, height=5,offset=0.0 ,**kwargs):
        if not self._initialized:
            self._initialized = True
        super().__init__(
            parent = camera.ui,
            model = Quad(radius=.015),
            texture = 'white_cube',
            texture_scale = (width, height),
            scale = (width*.1, height*.1),
            origin = (-.5,.5),
            position = (-.3,.4+offset),
            color = color.hsv(0, 0, .1, .9),
            )


        self.width = width
        self.height = height
        self.close = True
        for key, value in kwargs.items():
            setattr(self, key, value)

    def buttonopeclose(self):
        if self.close:
            self.open()
            self.close = False
        else:
            self.closeinv()
            self.close = True

    def closeinv(self):
        self.disable()

    def open(self):
        self.enable()

    def find_free_spot(self):
        for y in range(self.height):
            for x in range(self.width):
                GRIDPOS = [(int(e.x * self.texture_scale[0]), int(e.y * self.texture_scale[1])) for e in self.children]
                print(GRIDPOS)

                if not (x, -y) in GRIDPOS:
                    print('found free spot:', x, y)
                    return x, y


    def update(self):
       if held_keys["right mouse"]:
           for h in ITEMS:
               pass
             # if h.hovered:
                 # print(ITEMS[h])
                 # destroy(h)
                 # print(ITEMS[h])
                  #del self.itmes[h]
    def child(self):
       return len(self.children)


    def append2(self,item_texture, x=0, y=0,):
        print('add item:', item_texture[0])

        if len(self.children) >= self.width*self.height:
            print('inventory full')
            error_message = Text('<red>Inventory is full!', origin=(0,-1.5), x=-.5, scale=2)
            destroy(error_message, delay=1)
            return


        x, y = self.find_free_spot()

        icon = Draggable(
            parent= self,
            model = 'quad',
            texture = item_texture[1],
            color = color.white,
            scale_x = 1/self.texture_scale[0],
            scale_y = 1/self.texture_scale[1],
            origin = (-.5,.5),
            x = x * 1/self.texture_scale[0],
            y = -y * 1/self.texture_scale[1],
            z = -1,
            )
        name = item_texture[0].title()
        ITEMS[icon] = item_texture[0]

        print(name)
        icon.tooltip = Tooltip("gem")
        icon.tooltip.background.color = color.hsv(0,0,0,.8)
        print(icon.name)

        def drag():
            icon.org_pos = (icon.x, icon.y)
            icon.z = -2   # ensure the dragged item overlaps the rest

        def drop():
            icon.x = int((icon.x + (icon.scale_x/2)) * self.width) / self.width
            icon.y = int((icon.y - (icon.scale_y/2)) * self.height) / self.height
            icon.z = -1

            # if outside, return to original position
            if icon.x < 0 or icon.x >= 1 or icon.y > 0 or icon.y <= -1:
                icon.position = (icon.org_pos)
                return

            # if the spot is taken, swap positions
            for c in self.children:
                if c == icon:
                    continue

                if c.x == icon.x and c.y == icon.y:
                    print('swap positions')
                    c.position = icon.org_pos

        icon.drag = drag
        icon.drop = drop
alltext = {}
class LocalInventory(Entity):
    def __init__(self):

        super().__init__()

    def update(self):
        for x in alltext:
            alltext[x].text = f"x{ITEMS[x]}"

    def setif(self,ui):
        ix = 0
        k = 0
        for i in ITEMS:
            if (4 > ix):
                it = itemuis(0.59583336, (ix * .06) + 0.2, Texture[i])
                it.it.parent = ui
                it.button.tooltip = Tooltip(i)
                #print(i)
                alltext[i] = it.text
                ix+=1
            else:
                it = itemuis(0.74944445, (k * .06) + 0.2, Texture[i])
                it.it.parent = ui
                it.button.tooltip = Tooltip(i)
                #print(k)
                alltext[i] = it.text
                k += 1
        """
        x = 0
        y = 0
        thirdch = 0
        for i in ITEMS:
            if thirdch == 3:
                x = 0
                y = 0.06

            buton = Button(icon= Texture[i], scale=0.05, position=(x * 0.3, 0.47-y))
            buton.tooltip = Tooltip(i)
            x += 0.35
            #y+= 0.2
            wood = Text(text=f"x{ITEMS[i]}",color=color.black, position=(buton.x + 0.04, 0.49-y))
            alltext[i] = wood
            thirdch+= 1
            print(alltext)
            """

def addtoamount(item,amount):
    ITEMS[item] = ITEMS[item] + amount



class itemuis:
    def __init__(self,x,y,icon):
        self.x = x
        self.it = Entity(parent=camera.ui, position=(x, y))
        self.button = Button(parent=self.it, icon=icon, scale=.05)
        self.text = Text(text="x10", parent=self.it, position=(0.04, 0.02), scale=1.5)




