# QuadTree

class QuadTree:
    def __init__(self, w: int, h: int):
        self.UL: QuadTree | None = None
        self.UR: QuadTree | None = None
        self.LL: QuadTree | None = None
        self.LR: QuadTree | None = None
        self.points: list[tuple] = []
        self.aabb: tuple[int, int, int, int] = (0, 0, w - 1, h - 1) # UL, UR, LL, LR

    def insert(self, point: tuple[int, int]):
        pass

    def subdivide(self):
        pass