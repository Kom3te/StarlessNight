################
# main.py      #
# K.Toullec    #
# 22/11/2023   #
# 24/12/2024   #
# S2   IPI     #
################

#modules externes
import sys
import select
import tty 
import termios
import time

#mes modules
import Game
import Item
import Girl
import Room

#initialisation des différents éléments du jeu
def init(data):
	# creation des elements du jeu

    data['timeStep']=0.03

    data['game'] = Game.create(4,["clé rouge"],"background.txt",["bedroom.txt","bathroom.txt","livingroom.txt","secretroom.txt","start.txt","end.txt","livingroom2.txt"], (1,1), (110,6),(5,41), (6,99), (26,37))
   
    # interaction clavier
    data['old_settings']= termios.tcgetattr(sys.stdin)
    tty.setcbreak(sys.stdin.fileno())
    sys.stdout.write("\033[1;1H")
    sys.stdout.write("\033[2J")

#gestion des évènements clavier
def interact(data):

    #si une touche est appuyee
    if isData():
        c = sys.stdin.read(1)
        '''if data["saisi"]:
            data['code']+=c
            if c=="\n": fini'''
    
        if c == '\x1b':         # x1b is ESC
            quitGame(data)
        #aller à droite
        elif c=='d' :
            Game.move(data['game'],(1,0))
        #aller à gauche
        elif c=='q' :
            Game.move(data['game'],(-1,0))
        #aller en haut
        elif c=='z' :
            Game.move(data['game'],(0,-1))
        #aller en bas
        elif c=='s' :
            Game.move(data['game'],(0,1))
        #interagir avec un item
        elif c=='e':
            Game.start(data['game'])
            Game.set_items_dialogue(data['game'])
            Game.set_items_activated(data['game'])
            Game.change_room(data['game'])
            Game.get_interactions(data['game'])
            Game.end(data['game'])
    
#recuperation des evenements clavier
def isData():
    return select.select([sys.stdin], [], [], 0) == ([sys.stdin], [], [])

#affichage des différents éléments du jeu
def show(data):
    sys.stdout.write("\033[1;1H")
    Game.show(data['game'])
    sys.stdout.write("\n")
    #sys.stdout.flush()

#Boucle de simulation
def run(data):
    while 1:
        interact(data)
        show(data)
        time.sleep(data['timeStep'])

#lancement du jeu
def main(data):
    init(data)
    run(data)

#permet de quitter le jeu
def quitGame(data): 
    #couleur white
    sys.stdout.write("\033[37m")
    #couleur black
    sys.stdout.write("\033[40m")
    #efface la console
    sys.stdout.write("\033[2J")
    
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, data['old_settings'])
    sys.exit()

if __name__ == '__main__':
    data={'game':None, 'timeStep': None}
    main(data)