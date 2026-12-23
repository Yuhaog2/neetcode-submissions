class Vector2D:
    def __init__(self, vec: List[List[int]]):
        self.vec = vec 
        self.col = 0 
        self.row = 0
    def hasNext(self) -> bool:
        while self.row < len(self.vec) and self.col == len(self.vec[self.row]):
            self.row += 1
            self.col = 0
        return self.row < len(self.vec)
    def next(self) -> int:
        self.hasNext()
        value = self.vec[self.row][self.col]
        self.col += 1
        return value
        

