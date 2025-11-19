################
# main.py      #
# K.Toullec    #
# 22/11/2023   #
# 24/12/2024   #
# S2   IPI     #
################

import sys
import Item
import Room
import Girl

class Game:
    pass


def create(room_index, inventary, background, rooms, room_position, inventary_position, dialogue_position, deplacement_zone_x, deplacement_zone_y):
    
    #creation game
    game=Game()
    game.room_index=room_index
    game.inventary=[]
    for fn in rooms:
        game.rooms=[Room.create(fn) for fn in rooms]
    game.room_position=room_position
    game.inventary_position=inventary_position
    game.dialogue_position=dialogue_position
    game.deplacement_zone_x=deplacement_zone_x
    game.deplacement_zone_y=deplacement_zone_y
    game.dialogue=""

    game.items= Room.get_room_items(game.rooms[game.room_index])

    game.girl = Girl.create((25,32), "1", "girl.txt")
    #game.magic_door= Item.create("door.txt",(85,10),"la porte est fermée. La serrure est bleue.","3","False","clé bleue","La porte s'ouvre, vous entrez dans une étrange pièce.","rien")
    game.text2= Item.create("text2.txt", (32,30), "rien", "-1", False, "rien","rien","rien")
    game.text3= Item.create("text3.txt", (21,11), "rien", "-1", False, "rien", "rien", "rien")
    game.mom= Item.create("mom.txt", (88,15), "Est-ce que vous pouvez lui faire un calin?", "5", False, "rien", "rien", "rien")


    myfile = open(background, "r")   
    chaine=myfile.read()
    myfile.close()
    game.background=chaine.splitlines()
        
    return game

#accesseurs/mutateurs
def set_room_index(game, room_index):
    game.room_index=room_index

def get_room_index(game):
    return game.room_index

def set_inventary(game, inventary):
    game.inventary=inventary

def get_inventary(game):
    return game.inventary

def set_backbround(game, background):
    game.background = background

def get_background(game):
    return game.background

def set_rooms(game, rooms):
    game.rooms=rooms

def get_rooms(game):
    return game.rooms

def set_inventary_position(game, inventary_position):
    game.inventary_position=inventary_position

def get_inventary_position(game):
    return game.inventary_position

def set_rooms_position(game, rooms_position):
    game.rooms_position=rooms_position

def get_rooms_position(game):
    return game.rooms_position

def set_dialogue_position(game, dialogue_position):
    game.dialogue_position=dialogue_position

def get_dialogue_position(game):
    return game.dialogue_position

def set_deplacement_zone_x(game, deplacement_zone_x):
    game.deplacement_zone_x=deplacement_zone_x

def get_deplacement_zone_x(game):
    return game.deplacement_zone_x

def set_deplacement_zone_y(game, deplacement_zone_y):
    game.deplacement_zone_y=deplacement_zone_y

def get_deplacement_zone_y(game):
    return game.deplacement_zone_y

def to_inventary(game, item):
    game.inventary.append(item)

#déplacement du joueur et gestion des collisions
def move(game, direction):
    position=Girl.get_position(game.girl)
    next_position=(int(position[0]+direction[0]),int(position[1]+direction[1]))
    #p=Room.get_pixel(game.rooms[game.room_index], next_position)
    for item in game.items:
        #if p ==" " and game.deplacement_zone_x[0]<=next_position[0]<=game.deplacement_zone_x[1]:
        if game.deplacement_zone_x[0]<=next_position[0]<=game.deplacement_zone_x[1] and game.deplacement_zone_y[0]<=next_position[1]<=game.deplacement_zone_y[1]:
            #Girl.set_position(game.girl, next_position)
            if Item.test_shift(item, next_position)==False:
                Girl.set_position(game.girl, next_position)
            else :
                Girl.set_position(game.girl,position)
        else :
            Girl.set_position(game.girl,position)
    reset_items_dialogue(game)

#gestion des dialogues pour chaque item
def set_items_dialogue(game):
    girl_position=Girl.get_position(game.girl)
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_current_dialogue(item)!="rien":
                game.dialogue=Item.get_current_dialogue(item)

#gestion de l'écran de départ
def start(game):
    girl_position=Girl.get_position(game.girl)
    if game.room_index==4:
        for item in game.items :
            if Item.test_collision(item,girl_position):
                if Item.get_name(item)=="bed":
                    access=int(Item.get_access(item))
                    set_room_index(game,access)
                    Girl.set_position(game.girl,(55,28))


#gestion d'interactions spécifiques sur certains objets
def get_interactions(game):
    girl_position=Girl.get_position(game.girl)
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_name(item)=="desk" and Item.get_activated(item)==False:
                sys.stdout.write("\x1b[41;5H")
                game.dialogue=Item.get_current_dialogue(item)
                code=str(input("Entrez le code secret, celui-ci ne s'affichera pas, puis appuyez sur entrée pour valider ou quitter:"))
                if code==Item.get_key(item):
                    Item.set_activated(item, True)
                    game.dialogue=Item.get_current_dialogue(item)
                    game.inventary.append(Item.get_loot(item))
    for item in game.items :
        if Item.get_name(item)=="table" and Item.get_activated(item)==True:
            Room.add_item(game.rooms[game.room_index], game.text2)
    for item in game.items :
        if Item.get_name(item)=="nightstand" and Item.get_activated(item)==True:
            Room.add_item(game.rooms[game.room_index], game.text3)
        if Item.get_name(item)=="library" and Item.get_activated(item)==True:
            Room.add_item(game.rooms[game.room_index], game.mom)
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_name(item)=="door":
                if Item.get_access(item)=="2":
                    if "clé bleue" in game.inventary:
                        Item.set_access(item, "6")
    for item in game.items :
        if Item.get_name(item)=="mom":
            if Item.test_collision(item, girl_position):
                access=int(Item.get_access(item))
                set_room_index(game,access)


#gestion du changement de pièce par les portes et les flêches
def change_room(game):
    girl_position=Girl.get_position(game.girl)
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_activated(item)==True:
                if Item.get_name(item)=="door":
                    access=int(Item.get_access(item))
                    set_room_index(game,access)
                    game.items= Room.get_room_items(game.rooms[game.room_index])
                    for item in game.items :
                        if Item.get_name(item)=="arrow":
                            Girl.set_position(game.girl, Item.get_position(item))
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_name(item)=="arrow":
                index=str(get_room_index(game))
                access=int(Item.get_access(item))
                set_room_index(game,access)
                game.items= Room.get_room_items(game.rooms[game.room_index])
                for item in game.items :
                        if Item.get_name(item)=="door":
                            if Item.get_access(item)==index:
                                #Girl.set_position(game.girl, (int(Item.get_position(item)[0]+Item.get_zone[0]),int(Item.get_position(item)[1])+Item.get_zone[1]))
                                Girl.set_position(game.girl, (int(Item.get_position(item)[0]+5),int(Item.get_position(item)[1])+12))


#reinitialise le dialogue par une chaîne de caractère vide
def reset_items_dialogue(game):
    game.dialogue=""

#gestion de l'activation des items
def set_items_activated(game):
    girl_position=Girl.get_position(game.girl)
    for item in game.items :
        if Item.test_collision(item,girl_position):
            if Item.get_key(item)=="rien":
                game.dialogue=Item.get_current_dialogue(item)
                Item.set_activated(item,True)
                if Item.get_loot(item)!="rien":
                    if Item.get_loot(item) not in game.inventary:
                        game.inventary.append(Item.get_loot(item))
            if Item.get_key(item) in game.inventary and Item.get_name(item)!="desk":
                game.dialogue=Item.get_activated_dialogue(item)
                Item.set_activated(item,True)
                if Item.get_loot(item)!="rien" :
                    if Item.get_loot(item) not in game.inventary:
                        game.inventary.append(Item.get_loot(item))

#gestion de l'écran de fin
def end(game):
    if game.room_index==5:
        Girl.set_position(game.girl,(20,30))
        reset_items_dialogue(game)

#affiche tous les éléments du jeu dans le terminal
def show(game):
    for a in game.background:
        sys.stdout.write(a)
        sys.stdout.write("\n")
    
    game.items= Room.get_room_items(game.rooms[game.room_index])
    Room.show(game.rooms[game.room_index])

    Girl.show(game.girl)
    #print(Girl.get_position(game.girl))

    if game.dialogue!="":
        x = str(game.dialogue_position[0])
        y = str(game.dialogue_position[1])
        sys.stdout.write("\x1b["+y+";"+x+"H")
        if len(game.dialogue)>94:
            part1=game.dialogue[:94]
            part2=game.dialogue[94:]
            sys.stdout.write(part1)
            y = str(game.dialogue_position[1]+1)
            sys.stdout.write("\x1b["+y+";"+x+"H")
            sys.stdout.write(part2)
        else: sys.stdout.write(game.dialogue)

    
    #affiche l'inventaire à son emplacement
    i=0
    for e in range(len(game.inventary)):
        xi = str(game.inventary_position[0])
        yi = str(game.inventary_position[1] + int(e) + i)
        posi = "\x1b[" + yi + ";" + xi + "H"
        sys.stdout.write(posi)
        sys.stdout.write(game.inventary[e])
        i=i+1

if __name__ == '__main__':
    game=create(4,["clé rouge"],"background.txt",["bedroom.txt","bathroom.txt","livingroom.txt","secretroom.txt","start.txt","end.txt","livingroom2.txt"], (1,1), (110,6),(5,41), (6,99), (26,37))
    show(game)