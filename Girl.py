################
# girl.py      #
# K.Toullec    #
# 22/11/2023   #
# 24/12/2024   #
# S2   IPI     #
################

import sys

class Girl:
    pass

def create(position, color, image):
    # création girl
    girl = Girl()
    girl.position = position
    girl.color = '\x1b[3'+color+"m"
    girl.image = image
        
    return girl

def set_position(girl, position):
    girl.position = position

def get_position(girl):
    return girl.position

#affiche l'avatar de la fille dans le terminal
def show(girl):
    sys.stdout.write(girl.color)
    # ouverture fichier texte
    file = open(girl.image, "r") 
    chaine = file.read()

    # séparation des lignes
    liste_lignes = chaine.splitlines()
    
    girl.map = []
    
    # transformation en liste de liste
    for line in liste_lignes:
        girl.map.append(line)
    
    file.close()

    #affichage de la girl
    x=str(int(girl.position[0])-4)
    cpt=0
    for a in girl.map:
        y=str(int(girl.position[1]+cpt)-10)
        txt="\x1b["+y+";"+x+"H"
        sys.stdout.write(txt)
        sys.stdout.write(a)
        cpt+=1
    
    # Réinitialisation de la couleur du terminal à sa valeur par défaut
    sys.stdout.write("\033[0m")

if __name__ == "__main__":
    girl_cre = create((5, 12), "1", "girl.txt")
    show(girl_cre)