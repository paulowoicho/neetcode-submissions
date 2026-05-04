class TreeMap:
    
    def __init__(self):
        self.tree_map = {}

    def insert(self, key: int, val: int) -> None:
        self.tree_map[key] = val

    def get(self, key: int) -> int:
        return self.tree_map.get(key, -1)

    def getMin(self) -> int:
        if len(self.tree_map) == 0:
            return -1
        keys = self.tree_map.keys()
        return self.tree_map[min(keys)]

    def getMax(self) -> int:
        if len(self.tree_map) == 0:
            return -1
        keys = self.tree_map.keys()
        return self.tree_map[max(keys)]

    def remove(self, key: int) -> None:
        if key in self.tree_map:
            del self.tree_map[key]

    def getInorderKeys(self) -> List[int]:
        keys = list(self.tree_map.keys())
        return sorted(keys)

