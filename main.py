import tkinter as tk
from vista.main_vista import App
from datos.crear_tablas import crear_tablas

crear_tablas()

root = tk.Tk()
app = App(root)
root.mainloop()
