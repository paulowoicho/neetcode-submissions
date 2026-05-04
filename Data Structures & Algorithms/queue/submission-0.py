class Deque:
    
    def __init__(self):
        self._queue = []

    def isEmpty(self) -> bool:
        return False if len(self._queue) > 0 else True
        

    def append(self, value: int) -> None:
        self._queue.append(value)

    def appendleft(self, value: int) -> None:
        self._queue = [value] + self._queue 
        

    def pop(self) -> int:
        if len(self._queue) == 0:
            return -1
        last_element = self._queue[-1]
        self._queue = self._queue[:-1]
        return last_element
        

    def popleft(self) -> int:
        if len(self._queue) == 0:
            return -1
        
        first_element = self._queue[0]
        self._queue = self._queue[1:]
        return first_element
        
