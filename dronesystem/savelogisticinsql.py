import csv
from ursina import *
import buildgrid as pla
stuff = ["vault"]
#csv actualy
#items

AllBLOCKS = {}

def GAAB():
    """
    GET All Associated stuff for frone blocks
    :return:

    """

    for i in pla.PLACED:
        if pla.PLACED[i].nam in stuff:
            AllBLOCKS[i] = pla.PLACED[i]




def saveinsql():
    GAAB()
    with open("connection.csv","w",newline="") as csvf:
        wc = csv.writer(csvf)
        for i in AllBLOCKS:
            x = i[0]
            y = i[1]
            block = AllBLOCKS[i]
            itemsammount = len(block.items)
            typel = block.itemtype
            data = (x,y,block.nam,itemsammount,typel)
            wc.writerow(data)
            print(data)
           #mcursor.execute(com,data)


def loadfromcsv():
    with open("connection.csv","r",newline="") as csvr:
        reader = csv.reader(csvr)
        try:
            for v in reader:
                pos = (int(v[0]),int(v[1]))
                itemam = int(v[3])
                typel = v[4]
                #vault specific
                vaultb = pla.PLACED[pos]
                l = [typel for _ in range(itemam)]

                #print(l,"csv loaded")
                if l != []:
                    print(typel)
                    if typel != "":
                        print("??")
                        vaultb.items = l
                        vaultb.itemtype = typel
        except:
            print("empty csv file")

    #(x,y,block.nam,itemsammount,type)


