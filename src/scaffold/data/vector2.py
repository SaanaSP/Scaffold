class vector2:
    def __init__(self, *args):
        if len(args) == 1 and isinstance(args[0], (tuple, list)) and len(args[0]) == 2 and all(isinstance(i, (int, float)) for i in args[0]):
            self._x, self._y = args[0]
        elif len(args) == 2 and all(isinstance(i, (int, float)) for i in args):
            self._x, self._y = args
        else:
            raise ValueError("vector2 must be made with a tuple of 2 or three separate arguments, all int/float")

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def __repr__(self):
        return f"vector2({self.x}, {self.y})"

    def __add__(self, other: "vector2") -> "vector2":
        if not isinstance(other, vector2): return NotImplemented
        return vector2(self.x + other.x, self.y + other.y)

    __radd__ = __add__

    def __sub__(self, other: "vector2") -> "vector2":
        if not isinstance(other, vector2): return NotImplemented
        return vector2(self.x - other.x, self.y - other.y)

    def __rsub__(self, other: "vector2") -> "vector2":
        if not isinstance(other, vector2): return NotImplemented
        return vector2(other.x - self.x, other.y - self.y)

    def __mul__(self, other: int | float) -> "vector2":
        if not isinstance(other, (int, float)): return NotImplemented
        return vector2(self.x * other, self.y * other)

    __rmul__ = __mul__

    def __truediv__(self, other: int | float ) -> "vector2":
        if not isinstance(other, (int, float)): return NotImplemented
        return vector2(self.x / other, self.y / other)

    def __floordiv__(self, other: int | float) -> "vector2":
        return vector2(self.x // other, self.y // other)

    def __eq__(self, other) -> bool:
        if not isinstance(other, vector2): return NotImplemented
        return self.x == other.x and self.y == other.y

    @property
    def norm(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    magnitude = norm

    def normalise(self) -> "vector2":
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize a zero vector")
        return self / mag

    __invert__ = normalise

    def dot(self, other):
        if isinstance(other, vector2):
            return self.x * other.x + self.y * other.y
        raise TypeError("Can only dot product with another vector2")