import tkinter as tk
import random
from tkinter import messagebox

root = tk.Tk()#Skapar mallen
root.title("Gissnings spel")#Titeln på mallen

#Nummret skapas är programmet öppnas
Nummret = random.randint(1,100)

#Funktion för att kolla vad gissningen är i jämförelse med talet
def rätt_fel():
    gissa= int(gissning.get())
    # Jämför gissningen med det hemliga talet
    if  gissa == Nummret:
        # Visa en messagebox när användaren gissar rätt
        messagebox.showinfo("Du gissade rätt!","Grattis, du gissade rätt tal!")#Först namnet på popuppen och sedan vad popuppen visar
        resultat.config(text="Rätt!")
    elif gissa < Nummret:
        resultat.config(text="För lågt")
    else:
        resultat.config(text="För högt")


#Skapar widgets för input och text ovanför input
tk.Label(root, text="Gissa talet mellan 1 och 100:").pack()
gissning = tk.Entry(root)
gissning.pack()

#Skapar gissnings knappen med min funktion
koll = tk.Button(root, text="Gissa", command=rätt_fel)
koll.pack()

#Och ännu en widget där om man gissat för högt printas det för högt i mallen
resultat = tk.Label(root, text="")
resultat.pack()

root.mainloop()