import tkinter as tk
from tkinter import ttk
import mysql.connector

def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="detailing_ihn"
        )
        return conexion
    except mysql.connector.Error as err:
        print(f"Error al conectar a la base de datos: {err}")
        return None

def actualizar_dato(id, columna, nuevo_valor):
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            consulta = f"UPDATE cliente SET {columna} = %s WHERE id = %s"
            cursor.execute(consulta, (nuevo_valor, id))
            conexion.commit()
            print("Dato actualizado correctamente")
        except mysql.connector.Error as err:
            print(f"Error al actualizar el dato: {err}")
        finally:
            conexion.close()

def editar_celda(event, tree):
    item = tree.identify_row(event.y)
    columna = tree.identify_column(event.x)

    if item and columna:
        col_idx = int(columna.replace("#", "")) - 1
        id = tree.item(item, "values")[0]

        editor = tk.Toplevel()
        editor.title("Editar Dato")
        tk.Label(editor, text="Nuevo valor:").pack(pady=5)
        entrada = tk.Entry(editor)
        entrada.pack(pady=5)
        editor.geometry("250x100+800+370")

        def guardar():
            nuevo_valor = entrada.get()
            columnas = ["id", "nombre_completo", "telefono", "correo", "direccion", "fecha_ingreso"]
            columna_a_editar = columnas[col_idx]
            actualizar_dato(id, columna_a_editar, nuevo_valor)
            cargar_datos(tree)
            editor.destroy()

        tk.Button(editor, text="Guardar", command=guardar).pack(pady=10)

def obtener_datos():
    conexion = conectar_bd()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM cliente")
        datos = cursor.fetchall()
        conexion.close()
        return datos
    return []

def cargar_datos(tree): # Cargar datos en el Treeview
    datos = obtener_datos()
    tree.delete(*tree.get_children())  # Limpiar datos 
    for fila in datos:
        tree.insert("", "end", values=fila)

def crear_interfaz():
    ventana = tk.Tk()
    ventana.title("Visualización de Registro")
    ventana.geometry("900x400+500+220")
    ventana.iconbitmap("detailing v3\detailingihn.ico")
    #ventana.attributes("-alpha", 0.9)

    columnas = ("col1", "col2", "col3", "col4", "col5", "col6")
    tree = ttk.Treeview(ventana, columns=columnas, show="headings")

    # ENCABEZADOS
    tree.heading("col1", text="ID")
    tree.heading("col2", text="Nombre")
    tree.heading("col3", text="Teléfono")
    tree.heading("col4", text="Correo")
    tree.heading("col5", text="Dirección")
    tree.heading("col6", text="Fecha Ingreso")

    # Tamaño de las cceldas
    tree.column("col1", width=50)
    tree.column("col2", width=200)
    tree.column("col3", width=100)
    tree.column("col4", width=210)
    tree.column("col5", width=210)
    tree.column("col6", width=150)

    tree.pack(fill=tk.BOTH, expand=True)    # Colocar el Treeview en la ventana
    tree.bind("<Button-3>", lambda event: editar_celda(event, tree))

    cargar_datos(tree)

    # Botón para cargar los datos
    btn_cargar = tk.Button(ventana, text="Actualizar", command=lambda: cargar_datos(tree))
    btn_cargar.pack(pady=10)

    ventana.mainloop()

if __name__ == "__main__":
    crear_interfaz()
