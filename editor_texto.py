import tkinter as tk
from tkinter import filedialog

class EditorTexto:
    def __init__(self, root):
        self.root = root
        self.texto = tk.Text(root)
        self.texto.pack(fill=tk.BOTH, expand=True)

        # Botones
        self.botones_frame = tk.Frame(root)
        self.botones_frame.pack()

        self.guardar_button = tk.Button(self.botones_frame, text="Guardar", command=self.guardar_texto)
        self.guardar_button.pack(side=tk.LEFT)

        self.copiar_button = tk.Button(self.botones_frame, text="Copiar", command=self.copiar_texto, state="disabled")
        self.copiar_button.pack(side=tk.LEFT)

        self.pegar_button = tk.Button(self.botones_frame, text="Pegar", command=self.pegar_texto)
        self.pegar_button.pack(side=tk.LEFT)

    def guardar_texto(self):
        texto = self.texto.get("1.0", tk.END)
        path = filedialog.asksaveasfilename(defaultextension=".txt", initialdir="/", title="Guardar archivo")
        if path:
            with open(path, "w") as archivo:
                archivo.write(texto)

    def copiar_texto(self):
        texto_seleccionado = self.texto.selection_get()
        if texto_seleccionado:
            self.root.clipboard_clear()
            self.root.clipboard_append(texto_seleccionado)
            self.copiar_button.config(state="normal")
        else:
            self.copiar_button.config(state="disabled")

    def pegar_texto(self):
        texto = self.root.clipboard_get()
        self.texto.insert(tk.INSERT, texto)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Editor de Texto")
    editor = EditorTexto(root)
    root.mainloop()