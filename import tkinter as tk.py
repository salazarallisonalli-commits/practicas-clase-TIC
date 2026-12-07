import tkinter as tk
from tkinter import Toplevel

def abrir_ventana():
    nombre = entrada_nombre.get()
    edad = entrada_edad.get()
    nueva = Toplevel(ventana)
    nueva.title("Saludo")
    nueva.geometry("250x120")
    mensaje = f"Hola{nombre}, tienes {edad} años."
    tk.Label(nueva, text=mensaje).pack(pady=30)

ventana=tk.Tk()    
ventana.title("Datos personales")
ventana.geometry("300x150")

#caja 1: nombre
tk.Label(ventana, text="Nombre:").grid(row=0, column=0, padx=5, pady=10)
entrada_nombre = tk.Entry(ventana)
entrada_nombre.grid(row=0, column=1, padx=5, pady=10)

#caja 2:edad
tk.Label(ventana, text="Edad:").grid(row=1, column=0, padx=5, pady=10)
entrada_edad = tk.Entry(ventana)
entrada_edad.grid(row=1, column=1, padx=5, pady=10)

#boton
boton = tk.Button(ventana, text="Mostrar saludo", command=abrir_ventana)
boton.grid(row=2, column=0, columnspan=2, pady=15)

ventana.mainloop()