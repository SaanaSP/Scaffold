from .data import vector3
from .items import item

class _camera(item):
    def __init__(self):
        super().__init__(None, "camera")
        self._position = vector3(0, 0, 0)
        self._rotation = vector3(0, 0, 0)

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

    @property
    def rotation(self) -> vector3:
        return self._rotation

    @rotation.setter
    def rotation(self, val: vector3):
        if not isinstance(val, vector3):
            raise ValueError("rotation must be a vector3")
        old = self._rotation
        self._rotation = vector3(val.x, val.y % 360, val.z)
        self._onchanged("rotation", old, val)

camera = _camera()