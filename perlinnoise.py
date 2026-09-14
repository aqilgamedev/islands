import math

from noise import pnoise2
import perlin_noise as pe


class Noise:
    def __init__(self,height, width):
        self.height = height
        self.width = width
        self.scale = 32
        self.octaves = 4
        self.lacunarity = 1.3
        self.persistance = 0.5
        self.offset = 8

    def create_map(self,seed):

        xpix, ypix = self.width + 1, self.height + 1
        value = {}
        for y in range(ypix):
            for x in range(xpix):
                noise = 0
                amp = 1
                freq = 1

                for o in range(1, self.octaves):
                    perlin =  pe.PerlinNoise(octaves=o * 2, seed= seed)
                    noise += perlin.noise([(x / xpix) * freq, (y / ypix) * freq])
                    amp = amp * self.lacunarity
                    freq *= self.persistance

                value[(x,y)] = self.clamp01(noise)


        return  value




    def fallof(self,size):
        falloff = {}
        for y in range(size):
            for x in range(size):
                vx = y/size * 2-1
                vy = x/size * 2-1

                value = self.max(abs(vx),abs(vy))
                falloff[(x,y)] = self.evaluate(value)
        return falloff

    def evaluate(self,value):
        a = 3
        b = 2.2
        v = (value**a)/((value**a) + ((b-b*value)**a))
        return v
        #Mathf.Pow(value, a)/(Mathf.Pow(value,a)+ Mathf.Pow(b-b*value,a));

    def clamp01(self,v):
        if(v<0):
            return 0
        elif(v>1):
            return 1
        else:
            return v

    def max(self,x,y):
        if(x >y):
            return x
        else:
            return y

    def mnoise(self):
        noisdata = {}

        for i in range(self.height):
            for j in range(self.width):

                perlin= pnoise2(i / self.scale,
                                j / self.scale,
                                octaves=self.octaves,
                                persistence=self.persistance,
                                lacunarity=self.lacunarity,
                                repeatx=64,
                                repeaty=64,
                                base=57
                                )

                #print(perlinh)
                noisdata[(j,i)] = perlin


        return noisdata

