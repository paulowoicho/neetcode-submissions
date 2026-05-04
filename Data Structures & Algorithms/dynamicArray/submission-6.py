class DynamicArray:
    
    def __init__(self, capacity: int):
        self._array = [None] * capacity

    def get(self, i: int) -> int:
        return self._array[i]

    def set(self, i: int, n: int) -> None:
        self._array[i] = n

    def pushback(self, n: int) -> None:
        self._array.sort(key=lambda x: x is None)
        if self._array[-1]:
            self.resize()
        for i in range(len(self._array)):
            if self._array[i] is None:
                self._array[i] = n
                break


    def popback(self) -> int:
        # self._array.sort(key=lambda x: x is None)
        for i, ele in enumerate(self._array[::-1]):
            if ele is not None:
                original_index = len(self._array) - 1 - i
                self._array[original_index] = None
                return ele

    def resize(self) -> None:
        extension = len(self._array) * [None]
        self._array = self._array + extension

    def getSize(self) -> int:
        elements = [ele for ele in self._array if ele is not None]
        return len(elements)
        
    def getCapacity(self) -> int:
        return len(self._array)
