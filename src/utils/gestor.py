# ==========================================================
# 1. Variables Globales y Datos
# ==========================================================
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
horas = [f"{h}:00" for h in range(8, 21)]

horarios = [["Libre" for _ in horas] for _ in dias]
clientes = {}
datos = []  # Variable global para la DB


# ==========================================================
# 2. Funciones de Manejo de Horarios
# ==========================================================
def mostrar_horario():
    print(f"{'dia/hora':<12}", end="")
    for hora in horas:
        print(f"{hora:<8}", end="")
    print()

    for i, dia in enumerate(dias):
        print(f"{dia:<12}", end="")
        for o in range(len(horas)):
            print(f"{horarios[i][o]:<8}", end="")
        print()


def reservar(dia, hora, nombre):
    if dia in dias and hora in horas:
        i = dias.index(dia)
        o = horas.index(hora)
        if horarios[i][o] == "Libre":
            horarios[i][o] = nombre
            print(f"Reservada para {nombre} el {dia} a las {hora}.")
        else:
            print(f"{nombre} no puede reservar porque esta ocupado por {horarios[i][o]}!")
    else:
        print("Día u hora inválida.")


# ==========================================================
# 3. Funciones de Manejo de Clientes
# ==========================================================
def agregar_cliente(dni, nombre):
    # Necesitas acceder a la variable 'clientes' que ya está definida globalmente arriba
    if dni in clientes:
        print(f"Cliente con DNI {dni} ya existe.")
    else:
        clientes[dni] = nombre
        print(f"Cliente {nombre} agregado con DNI {dni}.")


def buscar_cliente(dni):
    return clientes.get(dni, None)


def cargar_clientes(lista_clientes):
    # Aquí hay que tener CUIDADO con el uso de `globals()`.
    # Esto crea variables como _dni_1, _dni_2, etc., en el ámbito GLOBAL del módulo `gestor.py`.
    # Si quieres que sean accesibles en `main.py`, quizás sea mejor devolver los DNI.
    for i, (dni, nombre) in enumerate(lista_clientes, start=1):
        agregar_cliente(dni, nombre)
        globals()[f"_dni_{i}"] = dni


def imprimir_cliente_por_variable(varname):
    # Esta función depende fuertemente de `globals()`
    if varname in globals():
        dni = globals()[varname]
        nombre = clientes.get(dni, "Nombre no encontrado")
        print(f"{varname} -> DNI: {dni}, Nombre: {nombre}")
    else:
        print(f"Variable {varname} no está definida.")


# ==========================================================
# 4. Funciones de Conexión a Base de Datos
# ==========================================================
import mysql.connector


def carga_inicial():
    global datos  # Necesitas la palabra global para modificarla
    conn = None
    cursor = None
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="",
            database="complejodeportivo"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT id, tipo FROM canchas")
        filas = cursor.fetchall()
        datos = [{'id': fila[0], 'nombre': fila[1]} for fila in filas]  # Asigna a la variable global
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
