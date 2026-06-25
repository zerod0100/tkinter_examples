import tkinter as tk
from tkinter import ttk, messagebox
from translate import Translator

# Inicializar el traductor
translator = Translator()

def traducir():
    try:
        texto = entrada_texto.get("1.0", "end-1c")
        idioma_destino = combo_destino.get()
        
        if not texto:
            messagebox.showwarning("Advertencia", "Por favor ingresa texto")
            return

        # Buscar el código del idioma
        codigo_idioma = list(LANGUAGES.keys())[list(LANGUAGES.values()).index(idioma_destino)]
        
        # Traducir
        traduccion = translator.translate(texto, dest=codigo_idioma)
        
        # Mostrar resultado
        resultado_texto.delete("1.0", "end")
        resultado_texto.insert("end", traduccion)
        
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Configuración de la Ventana Principal
app = tk.Tk()
app.title("Traductor Python - VSCode")
app.geometry("500x400")

# Widgets
label_titulo = tk.Label(app, text="Traductor", font=("Arial", 18))
label_titulo.pack(pady=10)

entrada_texto = tk.Text(app, height=5, width=50)
entrada_texto.pack()

# Selección de idioma
lista_idiomas = list(LANGUAGES.values())
combo_destino = ttk.Combobox(app, values=lista_idiomas, state="readonly")
combo_destino.set("spanish") # Idioma por defecto
combo_destino.pack(pady=10)

btn_traducir = tk.Button(app, text="Traducir", command=traducir)
btn_traducir.pack()

resultado_texto = tk.Text(app, height=5, width=50, bg="#f0f0f0")
resultado_texto.pack(pady=10)

app.mainloop()

