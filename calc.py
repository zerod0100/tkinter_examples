#calculadora con interzaz grafica incluidos las funciones 

from tkinter import *

def click_boton(valor):
    entrada.insert(END, valor)
def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, END)              
        entrada.insert(END, resultado)
    except Exception as e:
        entrada.delete(0, END)
        entrada.insert(END, "Error")
def limpiar():
    entrada.delete(0, END)
ventana = Tk()
ventana.title("Calculadora")
entrada = Entry(ventana, width=35, borderwidth=5)
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
botones = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1),
    ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('C', 5, 0)
]
for (text, row, col) in botones:
    if text == '=':
        boton = Button(ventana, text=text, padx=20, pady=20, command=calcular)
    elif text == 'C':
        boton = Button(ventana, text=text, padx=20, pady=20, command=limpiar)
    else:
        boton = Button(ventana, text=text, padx=20, pady=20, command=lambda t=text: click_boton(t))
    boton.grid(row=row, column=col)
ventana.mainloop()


