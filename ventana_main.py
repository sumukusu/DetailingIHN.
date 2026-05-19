import tkinter as tk
import ventana_toplevel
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

def registrar_cliente(nombre, telefono, correo, direccion, fecha_ingreso):
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            consulta = "INSERT INTO cliente (nombre_completo, telefono, correo, direccion, fecha_ingreso) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(consulta, (nombre, telefono, correo, direccion, fecha_ingreso))
            conexion.commit()
        except mysql.connector.Error as err:
            print(f"Error al registrar cliente: {err}")
        finally:
            conexion.close()

def crear_ventana_principal():
    ventana_main = tk.Tk()
    ventana_main.title("Detailing I.H.N")
    ventana_main.geometry("640x330+650+220")
    ventana_main.wm_iconbitmap("detailing v4\detailingihn.ico")
    
    tk.Label(ventana_main, text="Nombre:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
    entry_nombre = tk.Entry(ventana_main, width=40)
    entry_nombre.grid(row=0, column=1, padx=10, pady=10)
    

    tk.Label(ventana_main, text="Teléfono:").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
    entry_telefono = tk.Entry(ventana_main, width=40)
    entry_telefono.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(ventana_main, text="Correo:").grid(row=2, column=0, padx=10, pady=10, sticky=tk.W)
    entry_correo = tk.Entry(ventana_main, width=40)
    entry_correo.grid(row=2, column=1, padx=10, pady=10)

    tk.Label(ventana_main, text="Dirección:").grid(row=3, column=0, padx=10, pady=10, sticky=tk.W)
    entry_direccion = tk.Entry(ventana_main, width=40)
    entry_direccion.grid(row=3, column=1, padx=10, pady=10)

    tk.Label(ventana_main, text="Fecha de Ingreso:").grid(row=4, column=0, padx=10, pady=10, sticky=tk.W)
    entry_fecha_ingreso = tk.Entry(ventana_main, width=40)
    entry_fecha_ingreso.grid(row=4, column=1, padx=10, pady=10)

    def limpiar_campos():
        entry_nombre.delete(0, tk.END)
        entry_telefono.delete(0, tk.END)
        entry_correo.delete(0, tk.END)
        entry_direccion.delete(0, tk.END)
        entry_fecha_ingreso.delete(0, tk.END)

    def registrar():
        nombre = entry_nombre.get()
        telefono = entry_telefono.get()
        correo = entry_correo.get()
        direccion = entry_direccion.get()
        fecha_ingreso = entry_fecha_ingreso.get()
        if nombre and telefono and correo and direccion and fecha_ingreso:
            registrar_cliente(nombre, telefono, correo, direccion, fecha_ingreso)
            label_mensaje.config(text="¡CLIENTE REGISTRADO EXITOSAMENTE!", fg="green")
            limpiar_campos()
        else:
            label_mensaje.config(text="Debes rellenar todos los campos", fg="red")

    def ver_registro():
        ventana_toplevel.crear_interfaz()
    btn_registrar = tk.Button(ventana_main, text="Registrar", command=registrar, font=("Arial", 14, "bold"))
    btn_registrar.grid(row=9, column=1, padx=110, pady=20) #caracteristicas

    label_mensaje = tk.Label(ventana_main, text="", fg="green")
    label_mensaje.grid(row=8, column=1, columnspan=2, pady=10)

    btn_ver_registro = tk.Button(ventana_main, text="Base de datos", command=ver_registro, font=("Arial", 14, "bold"))
    btn_ver_registro.grid(row=1, column=9, padx=10, pady=2)
    ventana_main.mainloop()

if __name__ == "__main__":
    crear_ventana_principal()