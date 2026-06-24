class Node:
    def __init__(self, data):
        self.data  = data
        self.next =  None

class Secuencia:
    def __init__(self):
        self.head  = None

    def suma_positivos(self):
        actual = self.head
        total : int= 0
        while actual.next is not None:
            total += actual.data
            actual = actual.next
        return total
    
class NodeC:
    def __init__(self, data):
        self.data  = data
        self.next =  None
        self.prev = None

class ColaCircular:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    def insert(self, data):
        nuevo_nodo = Nodo(data)  # Creamos el nodo con el valor

        # Caso 1: La lista está vacía
        if self.size == 0:
            self.head = nuevo_nodo
            self.tail = nuevo_nodo
            nuevo_nodo.next = nuevo_nodo  # Se apunta a sí mismo
            nuevo_nodo.prev = nuevo_nodo  # Se apunta a sí mismo
        
        # Caso 2: Ya hay elementos (insertamos al final)
        else:
            nuevo_nodo.prev = self.tail     # El anterior del nuevo es la actual cola
            nuevo_nodo.next = self.head     # El siguiente del nuevo es la cabeza (circular)
            self.tail.next = nuevo_nodo     # La vieja cola apunta al nuevo
            self.head.prev = nuevo_nodo     # La cabeza apunta hacia atrás al nuevo nodo
            self.tail = nuevo_nodo          # Actualizamos quién es la cola
            
        self.size += 1
        return True

    def insert_tail(self, x):
        nuevo_nodo = NodeC(x)
        if self.size == 0
            return False
        else:
            self.tail.next = nuevo_nodo
        nuevo_nodo.next = self.head
        self.tail = nuevo_nodo
        self.size += 1
    def dequeue(self):
        #tata verificacion si esta vacia queseyo
        self.head.prev = self.tail.prev
        self.tail.next = self.head
        self.tail = self.tail.prev
        if self.head is None:
            self.head = None
            self.tail = None
            return False
        return True

    def insert_last(self,x :NodeC):
        if self.head is None:
            self.head = x
            self.tail = x
            #y los demas
            return
        x.next = self.head
        x.prev = self.tail
        self.tail.next = x
        self.head.prev = x
        self.tail = x

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class ListaSimple:
    def __init__(self):
        self.head = None

    def maximo_par(self):
        actual =  self.head
        maximo = 0 
        if self.head is None:
            return 0
        while actual is not None:
            if actual.data % 2 == 0 and actual.data > maximo:
                maximo = actual.data
            actual = actual.next

        return maximo
        
    def insertar_en_medio(self, x):
    length = self.tamanio_lista()
    nuevo = Node(x)  # Creamos el nodo con el valor recibido
    
    # Caso borde: Si la lista está vacía, se vuelve el primer elemento
    if self.head is None:
        self.head = nuevo
        return
        
    # Calculamos cuántos pasos dar para quedar parados justo ANTES de la mitad
    # Si mide 4 (par): (4-1)//2 = 1 paso. Queda en el segundo nodo (posición central izquierda).
    # Si mide 3 (impar): (3-1)//2 = 1 paso. Queda en el primer nodo antes del centro.
    pasos_al_medio = (length - 1) // 2
    
    actual = self.head
    for _ in range(pasos_al_medio):
        actual = actual.next
        
    # Ahora viene el "Orden Sagrado" de los enlaces para no romper la lista:
    nuevo.next = actual.next  # 1. El nuevo nodo apunta al que era el siguiente
    actual.next = nuevo       # 2. El nodo actual ahora apunta al nuevo nodo