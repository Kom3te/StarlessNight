################
# Item.py      #
# K.Toullec    #
# 22/11/2023   #
# 24/12/2024   #
# S2   IPI     #
################

import sys

class Item:
    pass

def create(filename, position, dialogue, access, activated, key, activated_dialogue, loot):

    #creation item
    item=Item()
    item.position=position
    item.dialogue=dialogue
    item.access=access
    item.activated=activated
    item.key=key
    item.activated_dialogue=activated_dialogue
    item.loot=loot


    myfile = open(filename, "r")   
    chaine=myfile.read()
    myfile.close()

    data=chaine.split("<data>\n")
    item.name=data[0]
    #item.zone=(data[1],data[2])
    item.length=data[1]
    item.height=data[2]
    item.color='\x1b[3'+data[3]+"m"
    item.image=data[4].splitlines()

    return item


def set_name(item, name):
    item.name=name

def get_name(item):
    return item.name

def set_position(item, position):
    item.position = position

def get_position(item):
    return item.position

def set_dialogue(item,dialogue):
    item.dialogue=dialogue 

def get_dialogue(item):
    return item.dialogue 

def set_access(item,access):
    item.access=access

def get_access(item):
    return item.access 

def set_activated(item, activated):
    item.activated=activated 

def get_activated(item):
    return item.activated 

def set_key(item,key):
    item.key=key 

def get_key(item):
    return item.key 

def set_activated_dialogue(item,activated_dialogue):
    item.activated_dialogue=activated_dialogue 

def get_activated_dialogue(item):
    return item.activated_dialogue 

def set_loot(item,loot):
    item.loot=loot 

def get_loot(item):
    return item.loot

def set_zone(item, zone):
    item.zone=zone

def get_zone(item):
    return item.zone

#permet de récuperer le dialogue normal puis le 2eme dialogue si l'item est activé
def get_current_dialogue(item):
    if item.activated and item.activated_dialogue!="rien":
        return item.activated_dialogue
    if item.dialogue!="rien":
        return item.dialogue
    else : return " "

#gestion des collisisons avec les items afin d'afficher le dialogue si nous sommes dans la zone de l'item
def test_collision(item, position):
    xmin=int(item.position[0])-1
    ymin=int(item.position[1])-1
    xmax=int(item.position[0])+int(item.length)+1
    ymax=int(item.position[1])+int(item.height)+1
    if xmin<=position[0]<=xmax and ymin<=position[1]<=ymax:
        return True
    else : return False

#gestion des collisions avec les items pour ne pas les traverser
def test_shift(item, position):
    xmin=int(item.position[0])
    ymin=int(item.position[1])
    xmax=int(item.position[0])+int(item.length)
    ymax=int(item.position[1])+int(item.height)
    if xmin<=position[0]<=xmax and ymin<=position[1]<=ymax:
        '''txt = "\033[100;100H"
        sys.stdout.write(txt)
        sys.stdout.write(str(xmin))
        sys.stdout.write(str(ymin))'''
        return True
    else : return False

#affichage de l'item dans le terminal
def show(item):
    for a in range(0, len(item.image)):
        x = str(int(item.position[0]))
        y = str(int(item.position[1]) + a)
        txt = "\033[" + y + ";" + x + "H"
        sys.stdout.write(item.color)
        sys.stdout.write(txt)
        sys.stdout.write(item.image[a])
        sys.stdout.write("\n")

if __name__=="__main__":
    #item=create("bed.txt",(4,6),"bonjour","0","False","rien","rien","clé ancienne")
    item=create("door.txt",(85,10),"la porte est fermée. La serrure est bleue.","3","False","clé bleue","La porte s'ouvre, vous entrez dans une étrange pièce.","rien")
    show(item)
    #item=create(filename="bed.txt", position=[3,30], dialogue="bonjour", access=0, activated=False, key="clé rouge", activated_dialogue="bienvenue")
    #print(item.__dict__)