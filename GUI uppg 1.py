import tkinter as tk
from tkinter import messagebox


#Skapar mallen som alla mina knappar kommer vara i
root = tk.Tk()#Skapar mallen
root.title("Information")#Titeln på mallen
root.geometry("750x500")#och sedan dimensionerna den är i, första är bredden, andra är höjden.

#Textfältet
label1 = tk.Label(root, text="Namn:")#Skriver ut "namn:" för att visa anvädaren vart hen ska skriva sitt namn
label1.grid(row=0, column=0)#Bredvid inmatningsfältet
namn = tk.Entry(root)#Skapar ett täxtfält som kallas namn
namn.grid(row=0 ,column=1)#sätter ut den i mallen som jag skapade förut bredvid min label

#Jag gjorde sedan samma sak för de andra inputsen som ska samlas
label2 = tk.Label(root, text="Adress:")
label2.grid(row=2, column=0)
adress = tk.Entry(root)
adress.grid(row=2,column=1)


label3 = tk.Label(root, text="Personnummer:")
label3.grid(row=3, column=0)
personnummer = tk.Entry(root)
personnummer.grid(row=3,column=1)

telefon = tk.StringVar()#Skapar e variable för telefonen
telefon.set("Iphone")#Sätter iphone som standard valet, den är alltså iphone till man ändrar den
telefonval = ["Iphone","Samsung","Nokia", "Annan"]#Sen ger jag de olika telefonvalen
Telefon_Valet = tk.OptionMenu(root, telefon, *telefonval)#Som visas med en knapp, knappen har flera val med hjälp av tk.optionmenu
Telefon_Valet.grid(row= 7, column= 0)#sen sätter jag ut den i fönstret.


 #Funktion för knapptrycket
def knappklick():
    messagebox.showinfo("Bekräftelse", " Namn: " + namn.get() + " Adress: " + 
adress.get() + " Personnummer: " + personnummer.get() +" Telefon: " + telefon.get())#Messagebox.showinfo skapar en ny popup/ messgaebox med informationen tagen ifrån inmatningesfälten

button = tk.Button(root, text="Submit", command= knappklick)#Skapar en knapp med namnet submit, den anges en funktion och det är den vi skapade förut
button.grid(row=4, column=0, columnspan=4)#placerar ut den i ramen.



root.mainloop()