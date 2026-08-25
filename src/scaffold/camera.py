from .data import vector3

class _camera:
    def __init__(self):
        self.position = vector3(0, 0, 0)
        self.rotation = vector3(0, 0, 0)

camera = _camera()