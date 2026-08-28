import numpy as np

class vector3:
    def __init__(self, *args):
        if len(args) == 1 and isinstance(args[0], (tuple, list)) and len(args[0]) == 3 and all(isinstance(i, (int, float)) for i in args[0]):
            self._x, self._y, self._z = args[0]
            self._np = np.array([args[0][0], args[0][1], args[0][2], 0])
        elif len(args) == 3 and all(isinstance(i, (int, float)) for i in args):
            self._x, self._y, self._z = args
            self._np = np.array([args[0], args[1], args[2], 0])
        else:
            raise ValueError("vector3 must be made with a tuple of 3 or three separate arguments, all int/float")

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    @property
    def z(self):
        return self._z

    @property
    def np(self):
        return self._np

    def __repr__(self):
        return f"vector3({self.x}, {self.y}, {self.z})"

    def __add__(self, other: "vector3") -> "vector3":
        if not isinstance(other, vector3): return NotImplemented
        return vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    __radd__ = __add__

    def __sub__(self, other: "vector3") -> "vector3":
        if not isinstance(other, vector3): return NotImplemented
        return vector3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __rsub__(self, other: "vector3") -> "vector3":
        if not isinstance(other, vector3): return NotImplemented
        return vector3(other.x - self.x, other.y - self.y, other.z - self.z)

    def __mul__(self, other: int | float) -> "vector3":
        if not isinstance(other, (int, float)): return NotImplemented
        return vector3(self.x * other, self.y * other, self.z * other)

    __rmul__ = __mul__

    def __truediv__(self, other: int | float ) -> "vector3":
        if not isinstance(other, (int, float)): return NotImplemented
        return vector3(self.x / other, self.y / other, self.z / other)

    def __floordiv__(self, other: int | float) -> "vector3":
        return vector3(self.x // other, self.y // other, self.z // other)

    def __eq__(self, other) -> bool:
        if not isinstance(other, vector3): return NotImplemented
        return self.x == other.x and self.y == other.y and self.z == other.z

    @property
    def norm(self) -> float:
        return (self.x ** 2 + self.y ** 2 + self.z ** 2) ** 0.5

    magnitude = norm

    def normalise(self) -> "vector3":
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize a zero vector")
        return self / mag

    __invert__ = normalise

    def dot(self, other) -> int | float:
        if isinstance(other, vector3):
            return self.x * other.x + self.y * other.y + self.z * other.z
        raise TypeError("Can only dot product with another vector3")

    def cross(self, other):
        if isinstance(other, vector3):
            return vector3(
                self.y * other.z - self.z * other.y,
                self.z * other.x - self.x * other.z,
                self.x * other.y - self.y * other.x
            )
        raise TypeError("Can only cross product with another vector3")

    def __hash__(self) -> int:
        return hash(f"vector3(self.x, self.y, self.z)")