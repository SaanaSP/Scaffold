from typing import Tuple
import numpy.typing as npt
from ..data import vector3, vector2
from .item import item
from ..assets import image
from ..gl.items import planes
from ..checkowner import checkowner
from ..tlf import scene
from ..lists import assetlist
from ..data.transformations import computemodel

class plane(item):
    def __init__(
            self,
            parent: item,
            name: str="plane",
            size: vector2=vector2(1, 1),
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
        self._inlist = False
        if checkowner(self, scene):
            self._inlist = True
            planes.append(self)
        self._model: npt.NDArray = computemodel(self.position, self.rotation, vector3(self.size.x, self.size.y, 0))

    @property
    def parent(self) -> item:
        return self._parent

    @parent.setter
    def parent(self, value: item):
        old = self._parent
        if value is not old:
            if isinstance(value, item):
                value._children.append(self)
            if isinstance(old, item):
                old._children.remove(self)
        self._parent = value
        self._onchanged("parent", old, value)
        if self._inlist and checkowner(self, scene) == False:
            self._inlist = False
            planes.remove(self)
        elif not self._inlist and checkowner(self, scene) == True:
            self._inlist = True
            planes.append(self)

    @property
    def size(self) -> vector2:
        return self._size

    @size.setter
    def size(self, val: vector2):
        if not isinstance(val, vector2):
            raise ValueError("size must be a vector2")
        old = self._size
        self._size = val
        self._onchanged("size", old, val)#
        self._model = computemodel(self.position, self.rotation, vector3(self.size.x, self.size.y, 0))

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
        self._model = computemodel(self.position, self.rotation, vector3(self.size.x, self.size.y, 0))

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
        self._model = computemodel(self.position, self.rotation, vector3(self.size.x, self.size.y, 0))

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