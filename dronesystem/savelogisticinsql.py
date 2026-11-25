import mysql.connector as ms
from ursina import *
import buildgrid as pla
stuff = ["drone_loader","drone_unloader"]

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
    with ms.connect(host="localhost", user="root", passwd="sql@1234",database="csprj") as mycon:
        removeprev = "truncate table logistics"
        for i in AllBLOCKS:
            x = i[0]
            y = i[1]
            block = AllBLOCKS[i]
            itemsammount = block
            type = block.holdtype
            mcursor = mycon.cursor()
            mcursor.execute("select * from logistic")
            com = "insert into logistic values(%s,%s)"
            data = (x,y,block.nam,itemsammount,type)
            mcursor.execute(com,data)
            mycon.commit()





        #print(x,y,block.nam,itemsammount,type)


