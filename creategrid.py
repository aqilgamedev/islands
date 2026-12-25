from perlinnoise import  Noise
from ursina import *
import random



quad = load_model("quad",use_deepcopy=True)




class Tile:
    def __init__(self,pos):
        self.layer = ""
        self.destroyed = False
        #texture = Texture("images/pixil-frame-0 (2).png")
        # self.tile.texture = texture
        self.position = pos
        self.color = None
        self.scripts = []


class NoiseMakker:
    def __init__(self):
        # good seeds :
        self.height = 100
        self.width = 100

        self.seeds = [24, 20, 28, 47, 13, 17, 18, 13, 19, 31]  # 22 20,19,13,31
        self.noise = Noise(self.height, self.width)

        self.gridpos = {}
        self.regions = [
            {
                "name": "water",
                "hei": 0.01,
                "layer": "water",
                "color": color.blue
            },
            {
                "name": "sand",
                "hei": 0.188,
                "layer": "sand",
                "color": color.yellow
            },
            {
                "name": "land",
                "hei": 1,
                "layer": "land",
                "color": color.green
            },
        ]
        self.gridpos = {}
        self.height = 100
        self.width = 100
        self.size = 100
        self.creatgrid()

    def creatgrid(self):
        for y in range(self.height):
            for x in range(self.width):
                self.gridpos[(x,y)] = Tile((x,y))

    def getnoise(self,seed):
        chosen = seed
        realnoise = self.noise.create_map(chosen)
        return realnoise

    #the thing to be threaded


    def clamp01(self,v):
        if(v<0):
            return 0
        elif(v>1):
            return 1
        else:
            return v





class GridMaker:
    def __init__(self,pos):
        #good seeds :
        self.seeds = [24,20,28,47,13,17] #22
        self.gridpos = {} #key: (x,y): tile
        self.truelevel = Entity(model=Mesh(vertices=[], uvs=[],colors=[]), texture='white_cube')
        self.truelevel.position = pos
        self.height = 100
        self.width = 100
        self.size = 100
        self.regions = [
            {
                "name":"water",
                "hei":0.01,
                "layer":"water",
                "color":color.blue
            },
            {
                "name": "sand",
                "hei": 0.188,
                "layer": "sand",
                "color": color.yellow
            },
            {
                "name": "land",
                "hei": 1,
                "layer": "land",
                "color": color.green
            },
        ]
        self.noise = Noise(self.height,self.width)

    def worldtogrid(self,pos):
        grid_pos = (int(pos[0]),int(pos[1]))
        if grid_pos in grid_pos:
            return grid_pos
        else:
            return "not found"


    def colorit(self,noise):
        """
        bring color to the canvas
        :param noise:
        :return:
        """
        realnoise = noise
        #print(realnoise)
        #print(chosen)
        falloff = self.noise.fallof(self.size)
        for y in range(self.height):
            for x in range(self.width):
                grayscale = color.tint(color.white, realnoise[(x,y)])
                #print(realnoise[(x,y)])
                tile = self.gridpos[(x,y)]
                tile.color = grayscale
                falvalue = self.clamp01(realnoise[x,y]-falloff[x,y])
                for i in self.regions:
                    #print(i["layer"])
                    if (i["hei"] >= falvalue):
                        tile.color = i["color"]
                        tile.layer = i["layer"]

                        break



    def makingofrealmap(self):
        """part of making the island mesh"""
        for y in range(self.height):
            for x in range(self.width):
                self.truelevel.model.vertices += [Vec3(*e) + Vec3(x,y,0) for e in quad.generated_vertices]
                self.truelevel.model.uvs += quad.uvs

                colorr = []
                tilecol = self.gridpos[(x,y)].color
                for x in range(0, 6):
                    colorr.append(tilecol)
                self.truelevel.model.colors += colorr

        self.truelevel.model.generate()
        self.truelevel.name = "mains"
        self.truelevel.collider = "box"





    def creatgrid(self):
        """Makes an array like an empty canvas"""
        for y in range(self.height):
            for x in range(self.width):
                self.gridpos[(x,y)] = Tile((x,y))




    def clamp01(self,v):
        if(v<0):
            return 0
        elif(v>1):
            return 1
        else:
            return v





