# ==========================================================
# 1. Clases para el Árbol Binario de Búsqueda (Canchas)
# ==========================================================
class NodoCancha:
    def __init__(self, tipo, precio):
        self.tipo = tipo
        self.precio = precio
        self.izq = None
        self.der = None

class ABBCancha:
    def __init__(self):
        self.raiz = None

    def insertar(self, tipo, precio):
        self.raiz = self._insertar(self.raiz, tipo, precio)

    def _insertar(self, nodo, tipo, precio):
        if nodo is None:
            return NodoCancha(tipo, precio)
        if precio < nodo.precio:
            nodo.izq = self._insertar(nodo.izq, tipo, precio)
        elif precio > nodo.precio:
            nodo.der = self._insertar(nodo.der, tipo, precio)
        else:
            pass
        return nodo

    def buscar_por_tipo(self, tipo):
        return self._buscar_por_tipo(self.raiz, tipo)

    def _buscar_por_tipo(self, nodo, tipo):
        if nodo is None:
            return None
        if nodo.tipo == tipo:
            return nodo
        izquierda = self._buscar_por_tipo(nodo.izq, tipo)
        if izquierda:
            return izquierda
        return self._buscar_por_tipo(nodo.der, tipo)

    def mostrar_inorden(self):
        self._mostrar_inorden(self.raiz)

    def _mostrar_inorden(self, nodo):
        if nodo:
            self._mostrar_inorden(nodo.izq)
            print(f"Tipo: {nodo.tipo}, Precio: {nodo.precio}")
            self._mostrar_inorden(nodo.der)

# ==========================================================
# 2. Clase para el Grafo (Relaciones de Clientes)
# ==========================================================
class GrafoClientes:
    def __init__(self):
        self.grafo = {}

    def agregar_cliente(self, dni):
        if dni not in self.grafo:
            self.grafo[dni] = set()

    def agregar_relacion(self, dni1, dni2):
        self.agregar_cliente(dni1)
        self.agregar_cliente(dni2)
        self.grafo[dni1].add(dni2)
        self.grafo[dni2].add(dni1)

    def mostrar_relaciones(self):
        for dni, vecinos in self.grafo.items():
            print(f"{dni} está conectado con: {', '.join(vecinos)}")
