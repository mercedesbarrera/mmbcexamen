import tkinter as tk
from tkinter import messagebox, ttk
from controlador.controlador_biblioteca import Biblioteca


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Biblioteca")
        self.root.geometry("900x500")

        self.controlador = Biblioteca()


        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Mostrar Libros", command=self.refrescar_tree).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Registrar libro", command=self.ventana_registro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar libro", command=self.eliminar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Exportar CSV", command=self.exportar_csv).pack(side="left", padx=5)

        # -------- TREEVIEW --------
        self.tree = ttk.Treeview(
            self.root,
            columns=("id", "isbn", "titulo", "anio", "fecha_adquisicion",
                     "prestado", "numero_usuario", "fecha_prestamo"),
            show="headings"
        )

        columnas = ("id", "isbn", "titulo", "anio", "fecha_adquisicion",
                    "prestado", "numero_usuario", "fecha_prestamo")

        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110)

        self.tree.pack(fill="both", expand=True)

        self.refrescar_tree()


    def refrescar_tree(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        libros = self.controlador.mostrar_libro()

        for libro in libros:
            self.tree.insert("", tk.END, values=libro)


    def ventana_registro(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Registrar libro")
        ventana.geometry("400x500")

        campos = {}
        etiquetas = ["ID", "ISBN", "Título", "Año", "Fecha adquisición",
                     "Prestado", "Número usuario", "Fecha préstamo"]

        for etiqueta in etiquetas:
            tk.Label(ventana, text=etiqueta).pack()
            entry = tk.Entry(ventana)
            entry.pack()
            campos[etiqueta] = entry

        def guardar():
            try:
                self.controlador.crear_libro(
                    id=int(campos["ID"].get()),
                    isbn=campos["ISBN"].get(),
                    titulo=campos["Título"].get(),
                    anio=int(campos["Año"].get()),
                    fecha_adquisicion=campos["Fecha adquisición"].get(),
                    prestado=int(campos["Prestado (0/1)"].get()),
                    numero_usuario=campos["Número usuario"].get(),
                    fecha_prestamo=campos["Fecha préstamo"].get()
                )

                messagebox.showinfo("Éxito", "Libro registrado correctamente")
                self.refrescar_tree()
                ventana.destroy()

            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)


    def eliminar_libro(self):
        seleccionado = self.tree.selection()

        if not seleccionado:
            messagebox.showwarning("Aviso", "Selecciona un libro")
            return

        item = self.tree.item(seleccionado)
        id_libro = item["values"][0]

        try:
            self.controlador.eliminar_elemento(id_libro)
            messagebox.showinfo("Éxito", "Libro eliminado")
            self.refrescar_tree()
        except Exception as e:
            messagebox.showerror("Error", str(e))


    def exportar_csv(self):
        try:
            self.controlador.exportar_csv()
            messagebox.showinfo("Éxito", "CSV exportado correctamente")
        except Exception as e:
            messagebox.showerror("Error", str(e))
