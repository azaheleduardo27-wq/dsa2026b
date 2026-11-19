from s02t0101_linked_list import Node


#creando la clase de una lista enlazada
class singlylinkedlist:
    #constructor
    def __init__(self):
        self.head=None
    #metodo de inserccion de nodo en la lista
    def append(self, data):
        #crep el nodo
        new_node= Node(data)
        #si la lista esat vacia
        #apuntamos el head al nuevo nodo
        #que se creo
        if not self.head:
            self.head=new_node
            return
        #si la lista no esta vacia, hay 
        #que recorrer el nodo hasta llegar
        #al final de la lista 
        #estableciendo el nodo actual
        #como el primero de la lista
        current_node=self.head
        while current_node.next:
            current_node=current_node.next
        #que hacemos ahora?
        current_node.next=new_node

#1 ceo mi funcion principal
def main():
    #2 coloco el codigo ejecutable
    test_Node=Node("prueba")
    print (f"valor de nodo:{test_Node.data}")

#evaluo el valor de mane    
test_Node = Node ("prueba")

print (f"valor del nodo: {test_Node.data}")