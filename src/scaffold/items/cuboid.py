from typing import Tuple
from ..data import vector3
from .item import item
from ..assets import image
from ..gl.items import cuboids
from ..checkowner import checkowner
from ..tlf import scene
from ..lists import assetlist
from ..data.transformations import computemodel
from ..physics import collision

class cuboid(item):
    def __init__(
            self,
            parent: item,
            name: str="cuboid",
            size: vector3=vector3(1, 1, 1),
            position: vector3=vector3(0, 0, 0),
            rotation: vector3=vector3(0, 0, 0),
            colour: Tuple[float, float, float] = (1, 1, 1),
            texture: str | image | None=None):
        super().__init__(parent, name)
        self._size = size
        self._position = position
        self._rotation = rotation
        self._colour = colour
        if isinstance(texture, image):
            texture = texture.path
        self._texture = texture
        if checkowner(self, scene):
            cuboids.append(self)
        self._model = computemodel(self.position, self.rotation, self.size)

    @property
    def size(self) -> vector3:
        return self._size

    @size.setter
    def size(self, val: vector3):
        if not isinstance(val, vector3):
            raise ValueError("size must be a vector3")
        old = self._size
        self._size = val
        self._onchanged("size", old, val)
        self._model = computemodel(self.position, self.rotation, self.size)

    @property
    def position(self) -> vector3:
        return self._position

    @position.setter
    def position(self, val: vector3):
        if not isinstance(val, vector3):
            raise ValueError("position must be a vector3")
        old = self._position
        self._position = val
        self._onchanged("position", old, val)
        self._model = computemodel(self.position, self.rotation, self.size)

    @property
    def rotation(self) -> vector3:
        return self._rotation

    @rotation.setter
    def rotation(self, val: vector3):
        if not isinstance(val, vector3):
            raise ValueError("rotation must be a vector3")
        old = self._rotation
        self._rotation = vector3(val.x % 360, val.y % 360, val.z % 360)
        self._onchanged("rotation", old, val)
        self._model = computemodel(self.position, self.rotation, self.size)

    @property
    def colour(self) -> Tuple[float, float, float]:
        return self._colour

    @colour.setter
    def colour(self, val: Tuple[float, float, float]):
        if not isinstance(val, tuple):
            raise ValueError("colour must be a tuple")
        old = self._colour
        self._colour = val
        self._onchanged("colour", old, val)

    @property
    def texture(self) -> str | image | None:
        if self._texture is None:
            return None
        return assetlist.get(self._texture)

    @texture.setter
    def texture(self, value):
        old = self._texture
        if isinstance(value, image):
            self._texture = value.path
        elif isinstance(value, str):
            self._texture = value
        else:
            pass  # Error here
        self._onchanged("texture", old, value)

    def __hash__(self) -> int:
        return hash(f"cuboid({self.path})")

    def __contains__(self, other) -> bool:
        return collision(self, other)