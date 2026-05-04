from dataclasses import dataclass, field

@dataclass
class Node:
    val: int
    pointer: 'Node' = field(default=None)


class LinkedList:
    
    def __init__(self):
        self.head: Node | None = None
    
    def get(self, index: int) -> int:
        current_index = 0
        current_node = self.head
        while current_index <= index and current_node:
            if current_index == index:
                return current_node.val
            else:
                current_node = current_node.pointer
                current_index += 1
        return -1

    def insertHead(self, val: int) -> None:
        node = Node(val=val, pointer=self.head)
        self.head = node
        print('insert head', self.getValues())
        

    def insertTail(self, val: int) -> None:
        node = Node(val=val)
        if not self.head:
            self.head = node
            return

        current_node = self.head
        while current_node:
            if not current_node.pointer:
                break
            current_node = current_node.pointer
        current_node.pointer = node
        print('insert tail', self.getValues())

    def remove(self, index: int) -> bool:
        node_to_delete = None
        prev_node = None
        current_node = self.head
        current_index = 0

        while current_node:
            if current_index == index:
                node_to_delete = current_node
                break
            if current_index == index - 1:
                prev_node = current_node
            
            current_node = current_node.pointer
            current_index += 1

        if not current_node:
            return False
        
        if node_to_delete and prev_node:
            prev_node.pointer = node_to_delete.pointer
            node_to_delete.pointer = None
        
        elif node_to_delete and not prev_node:
            self.head = node_to_delete.pointer
            node_to_delete.pointer = None
        print('remove', self.getValues())
        return True
        

    def getValues(self) -> List[int]:
        values = []
        current_node = self.head
        while current_node:
            values.append(current_node.val)
            current_node = current_node.pointer
        
        return values
        
