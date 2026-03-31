import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Calculatrice")
fenetre.geometry("300x200")
#creation ecran qui va servir a afficher les resultat des chiffres
entrée = tk.Entry(fenetre,width = 10 , font=("Arial",20))
entrée.grid(row= 0 , column= 0, columnspan= 10)

#creation boutton chiffre
zero = tk.Button(fenetre,text="0", command= lambda: entrée.insert(tk.END,"0"))
un = tk.Button(fenetre,text="1", command= lambda: entrée.insert(tk.END, "1"))
deux = tk.Button(fenetre,text="2", command= lambda: entrée.insert(tk.END,"2"))
trois = tk.Button(fenetre,text="3", command= lambda: entrée.insert(tk.END,"3"))
quatre = tk.Button(fenetre,text="4", command= lambda: entrée.insert(tk.END,"4"))
cinq = tk.Button(fenetre,text="5", command= lambda: entrée.insert(tk.END,"5"))
six = tk.Button(fenetre,text= "6", command= lambda: entrée.insert(tk.END,"6"))
sept = tk.Button(fenetre,text="7", command= lambda: entrée.insert(tk.END,"7"))
huit= tk.Button(fenetre,text="8", command= lambda: entrée.insert(tk.END,"8"))
neuf=tk.Button(fenetre,text="9", command= lambda: entrée.insert(tk.END,"9"))
c = tk.Button(fenetre,text="C", command= lambda: entrée.delete(0,tk.END))
# fonction egalité
def calculer():
    egal = entrée.get()
    exp = eval(egal)
    entrée.delete(0,tk.END)
    entrée.insert(tk.END,str(exp))


#creation boutton operation arithmetique
addition = tk.Button(fenetre,text="+", command=lambda: entrée.insert(tk.END,"+"))
soustraction = tk.Button(fenetre,text="-", command=lambda: entrée.insert(tk.END,"-"))
division = tk.Button(fenetre,text="/", command=lambda: entrée.insert(tk.END,"/"))
multiplication = tk.Button(fenetre,text="*", command= lambda: entrée.insert(tk.END,"*"))
egalite = tk.Button(fenetre,text="=", command= calculer)
#placement button chiffre
un.grid(row = 1 , column = 0)
deux.grid(row= 1 , column = 1)
trois.grid(row = 1 , column = 2)
quatre.grid(row = 2 , column= 0)
cinq.grid(row=2 , column=1)
six.grid(row=2, column=2)
sept.grid(row=3, column=0)
huit.grid(row=3,column=1)
neuf.grid(row=3,column=2)
zero.grid(row = 4 , column= 0)
c.grid(row = 4, column= 1)
addition.grid(row= 5, column= 0)
soustraction.grid(row= 5, column= 1)
division.grid(row = 5, column = 2)
multiplication.grid(row = 5 , column= 3)
egalite.grid(row = 4 , column= 2)



#afficher la fenetre
fenetre.mainloop()
