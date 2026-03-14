#   http://pascal.ortiz.free.fr/contents/tkinter/tkinter/tkinter.pdf 


import tkinter
from tkinter import *
from tkinter import StringVar, Entry, Pack, Grid
# Création d'une fenêtre via Tkinter de 200*200
Fenetre = Tk()
Fenetre.geometry("1000x750")

Cadre_1 = Frame(Fenetre)
Cadre_1.pack()
Cadre_2 = Frame(Fenetre)
Cadre_2.pack()
Cadre_3 = Frame(Fenetre)
Cadre_3.pack()
Cadre_4 = Frame(Fenetre)
Cadre_4.pack()


Titre = tkinter.Label(Cadre_1, text="Mastermind", font=("Arial", 20, "bold"))
Titre.pack()

# Demander au joueur de sélectionner 4 couleurs
Règles = tkinter.Label(Cadre_1, text="Découvrez la combinaison de 4 couleurs parmi les suivantes : jaune, bleu, rouge, vert, blanc, noir, rose et violet", font=("Arial", 12, "italic"))
Règles.pack(anchor="w")


# Définition de la liste des couleurs du Mastermind
Couleurs = ["jaune","bleu","rouge","vert","blanc","noir", "violet", "rose"]
import random
random.shuffle(Couleurs)
del Couleurs[0:4]                             
Deviner=[]
Devinette=[]



#Intégration d'une boucle while jusqu'à ce que le joueur gagne
Réponse_1 = Entry(Cadre_2)
Réponse_1.grid(row=1, column=1, padx=20)

Réponse_2 = Entry(Cadre_2)
Réponse_2.grid(row=1, column=2, padx=20)

Réponse_3 = Entry(Cadre_2)
Réponse_3.grid(row=1, column=3, padx=20)

Réponse_4 = Entry(Cadre_2)
Réponse_4.grid(row=1, column=4, padx=20)

def Fonction_Valider() :
    global Deviner, Devinette
    del Deviner[0:4]
    del Devinette[0:4]
    Deviner.append(Réponse_1.get())
    Deviner.append(Réponse_2.get())
    Deviner.append(Réponse_3.get())
    Deviner.append(Réponse_4.get())
    Devinette=Deviner.copy()

ligne=0
def Couleurs_mots() :
    global ligne
    ligne=ligne+1
    Numéro_ligne = tkinter.Label(Cadre_4, text=ligne)
    Numéro_ligne.grid(row=ligne, column=2, padx=20, pady=7)

    if Deviner[0]==Couleurs[0] :
        Devinette[0]= tkinter.Label(Cadre_4, text= Deviner[0], bg="green")
        Devinette[0].grid(row=ligne, column=3, padx=20, pady=7, ipadx=20)
    elif Deviner[0]!=Couleurs[0] and (Deviner[0]==Couleurs[1] or Deviner[0]==Couleurs[2] or Deviner[0]==Couleurs[3]) :
        Devinette[0]= tkinter.Label(Cadre_4,text= Deviner[0], bg="yellow")
        Devinette[0].grid(row=ligne, column=3, padx=20, pady=7, ipadx=20)
    else :
        Devinette[0]= tkinter.Label(Cadre_4,text= Deviner[0], bg="red")
        Devinette[0].grid(row=ligne, column=3, padx=20, pady=7, ipadx=20)

    if Deviner[1]==Couleurs[1] :
        Devinette[1]= tkinter.Label(Cadre_4,text= Deviner[1], bg="green")
        Devinette[1].grid(row=ligne, column=4, padx=20, pady=7, ipadx=20)
    elif Deviner[1]!=Couleurs[1] and (Deviner[1]==Couleurs[0] or Deviner[1]==Couleurs[2] or Deviner[1]==Couleurs[3]) :
        Devinette[1]= tkinter.Label(Cadre_4,text= Deviner[1], bg="yellow")
        Devinette[1].grid(row=ligne, column=4, padx=20, pady=7, ipadx=20)
    else :
        Devinette[1]= tkinter.Label(Cadre_4,text= Deviner[1], bg="red")
        Devinette[1].grid(row=ligne, column=4, padx=20, pady=7, ipadx=20)

    if Deviner[2]==Couleurs[2] :
        Devinette[2]= tkinter.Label(Cadre_4,text= Deviner[2], bg="green")
        Devinette[2].grid(row=ligne, column=5, padx=20, pady=7, ipadx=20)
    elif Deviner[2]!=Couleurs[2] and (Deviner[2]==Couleurs[0] or Deviner[2]==Couleurs[1] or Deviner[2]==Couleurs[3]) :
        Devinette[2]= tkinter.Label(Cadre_4,text= Deviner[2], bg="yellow")
        Devinette[2].grid(row=ligne, column=5, padx=20, pady=7, ipadx=20)
    else :
        Devinette[2]= tkinter.Label(Cadre_4,text= Deviner[2], bg="red")
        Devinette[2].grid(row=ligne, column=5, padx=20, pady=7, ipadx=20)

    if Deviner[3]==Couleurs[3] :
        Devinette[3]= tkinter.Label(Cadre_4,text= Deviner[3], bg="green")
        Devinette[3].grid(row=ligne, column=6, padx=20, pady=7, ipadx=20)
    elif Deviner[3]!=Couleurs[3] and (Deviner[3]==Couleurs[0] or Deviner[3]==Couleurs[1] or Deviner[3]==Couleurs[2]) :
        Devinette[3]= tkinter.Label(Cadre_4,text= Deviner[3], bg="yellow")
        Devinette[3].grid(row=ligne, column=6, padx=20, pady=7, ipadx=20)
    else :
        Devinette[3]= tkinter.Label(Cadre_4,text= Deviner[3], bg="red")
        Devinette[3].grid(row=ligne, column=6, padx=20, pady=7, ipadx=20)

Retour_1 = tkinter.Label(Cadre_3, text="Essaie encore ! Découvrez la combinaison de 4 couleurs parmi les suivantes : jaune, bleu, rouge, vert, blanc, noir, violet, rose")
Retour_2 = tkinter.Label(Cadre_3, text="Bravo, tu as gagné !")
def Retour_joueur() :
    if Deviner[0]!=Couleurs[0] or Deviner[1]!=Couleurs[1] or Deviner[2]!=Couleurs[2] or Deviner[3]!=Couleurs[3] :
        Retour_1.grid(row=1)
    elif Deviner[0]==Couleurs[0] and Deviner[1]==Couleurs[1] and Deviner[2]==Couleurs[2] and Deviner[3]==Couleurs[3] :
        Retour_1.grid_forget()
        Retour_2.grid(row=1)

def Fonctions() :
    Fonction_Valider()
    Retour_joueur()
    Couleurs_mots()

Valider = Button(Cadre_3, text="Valider", command=Fonctions)
Valider.grid(row=0, pady=10)


Fenetre.mainloop()
        
