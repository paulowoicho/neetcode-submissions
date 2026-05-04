class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class Deque:
    
    def __init__(self):
        self.head = None
        self.tail = None


    def isEmpty(self) -> bool:
        return not self.head

    def append(self, value: int) -> None:
        node = Node(value=value)
        # If there is no head, queue is empty
        if not self.head:
            self.head = node
            self.tail = node
            return
        # If there is a tail
        if self.tail:
            self.tail.next_node = node
            node.previous_node = self.tail
            self.tail = node

    def appendleft(self, value: int) -> None:
        node = Node(value=value)
        if not self.head:
            self.head = node
            self.tail = node
            return
        self.head.previous_node = node
        node.next_node = self.head
        self.head = node 

    def pop(self) -> int:
        if self.tail:
            node = self.tail
            self.tail = node.previous_node
            if self.tail:  # If there is still a node left
                self.tail.next_node = None
            else:  # If the deque is now empty
                self.head = None
            return node.value
        return -1
        
    def popleft(self) -> int:
        if self.head:
            node = self.head
            self.head = node.next_node
            if self.head:  # If there is still a node left
                self.head.previous_node = None
            else:  # If the deque is now empty
                self.tail = None
            node.next_node = None
            return node.value
        return -1
        
