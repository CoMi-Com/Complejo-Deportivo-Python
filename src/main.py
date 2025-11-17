# ==========================================================
# 1. Importaciones
# ==========================================================
# Importa funciones y variables del módulo gestor
from src.utils.gestor import (
    mostrar_horario, reservar, cargar_clientes, clientes,
    carga_inicial, clientes as clientes_dict # Renombramos `clientes` para claridad
)
# Importa las clases de estructuras de datos
from src.models.estructuras import ABBCancha, GrafoClientes

# ==========================================================
# 2. Lógica de Ejecución
# ==========================================================

# 1. Carga inicial de la DB
carga_inicial()
# print(datos) # No se usa aquí a menos que gestor.py devuelva el valor

# 2. Demostración de horarios
print("\n--- Horario Inicial ---")
mostrar_horario()
reservar("Martes", "10:00", "Carlos")
reservar("Martes", "10:00", "Equipo B") # No se reserva
reservar("Martes", "11:00", "Equipo c")
print("\n--- Horario actualizado ---")
mostrar_horario()

# 3. Carga de clientes
lista_clientes = [
    ("27384635", "Carlos"),
    ("27283793", "Omar"),
    ("28912175", "Sofia"),
    ("48572918", "Jesus"),
    ("49405768", "Jimmy")
]
cargar_clientes(lista_clientes) # Esto llena el diccionario 'clientes' en gestor.py

# 4. Creación y demostración del ABB (Canchas)
canchas = [("5 vs 5", 50), ("11 vs 11", 100)]
arbol = ABBCancha()
for nombre, precio in canchas:
    arbol.insertar(nombre , precio)

print("\n--- Árbol de Canchas (Inorden) ---")
arbol.mostrar_inorden()

# 5. Creación y demostración del Grafo de Clientes
grafo = GrafoClientes()

# Para manejar los DNI sin las variables globales tipo _dni_1,
# se recomienda acceder directamente al diccionario 'clientes' (o 'clientes_dict' aquí)
dnis = list(clientes_dict.keys())
dni1 = dnis[0] # "27384635"
dni2 = dnis[1] # "27283793"
dni3 = dnis[2] # "28912175"

# Construcción de la relación (usando solo el DNI para simplificar)
grafo.agregar_relacion(dni1, dni2)
grafo.agregar_relacion(dni1, dni3)

print("\n--- Relaciones del Grafo ---")
grafo.mostrar_relaciones()
