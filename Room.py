################
# Room.py      #
# K.Toullec    #
# 22/11/2023   #
# 24/12/2024   #
# S2   IPI     #
################

import sys
import Item

class Room:
    pass


def create(filename):
    
    #creation room
    room=Room()
    room.items=[]
    myfile = open(filename, "r")   
    chaine=myfile.read()
    myfile.close()

    data=chaine.split("<items>\n")
    room.image=data[0].splitlines()
    items_descr=data[1].split("<item>\n")
    for i in items_descr:
        item_descr=i.splitlines()
        activ=True
        if item_descr[5]=="False":
            activ=False
        else : activ=True
        item=Item.create(item_descr[0],position=(int(item_descr[1]),int(item_descr[2])),dialogue=item_descr[3],access=item_descr[4],activated=activ,key=item_descr[6], activated_dialogue=item_descr[7], loot=item_descr[8])
        room.items.append(item)

    return room


#renvoie le contenu d'une case donnée
'''def get_pixel(room,position):
    return (room.image[position[1]][position[0]])'''

#permet d'avoir la liste des items de la pièce demandée
def get_room_items(room):
    return room.items

#permet de rajouter un item à la liste des items d'une pièce
def add_item(room, item):
    room.items.append(item)

#affichage des pièces dans le terminal
def show(room):
    txt = "\033[0;0H"
    sys.stdout.write(txt)
    for a in room.image:
        sys.stdout.write(a)
        sys.stdout.write("\n")
    for i in room.items:
        Item.show(i)

if __name__ == '__main__':
    room=create("start.txt")
    show(room)