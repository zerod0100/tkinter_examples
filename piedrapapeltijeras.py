#juego piedra, papel o tijeras con interfaz gráfica usando tkinter

import random
import tkinter as tk
from tkinter import messagebox
class PiedraPapelTijeras:
    def __init__(self, master):
        self.master = master
        master.title("Piedra, Papel o Tijeras")

        self.label = tk.Label(master, text="Elige tu jugada:")
        self.label.pack()

        self.piedra_button = tk.Button(master, text="Piedra", command=lambda: self.jugar("piedra"))
        self.piedra_button.pack()

        self.papel_button = tk.Button(master, text="Papel", command=lambda: self.jugar("papel"))
        self.papel_button.pack()

        self.tijeras_button = tk.Button(master, text="Tijeras", command=lambda: self.jugar("tijeras"))
        self.tijeras_button.pack()

    def jugar(self, jugador):
        opciones = ["piedra", "papel", "tijeras"]
        computadora = random.choice(opciones)

        if jugador == computadora:
            resultado = "Empate"
        elif (jugador == "piedra" and computadora == "tijeras") or (jugador == "papel" and computadora == "piedra") or (jugador == "tijeras" and computadora == "papel"):
            resultado = "Ganaste"   
        else:
            resultado = "Perdiste"
        messagebox.showinfo("Resultado", f"Tu jugada: {jugador}\nJugada de la computadora: {computadora}\nResultado: {resultado}")
if __name__ == "__main__":
    root = tk.Tk()
    juego = PiedraPapelTijeras(root)
    root.mainloop()
    