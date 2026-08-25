import math
import sys

from .items import item, folder
from .data import vector3, keys
from .camera import camera

tlf = sys.modules[__name__]

tlf.inputs = []
tlf.delta = 0

class _game(item):
    def __init__(self):
        super().__init__(None, "game")

    onstartreg = []
    @classmethod
    def onstart(cls, func):
        cls.onstartreg.append(func)

    onupdatereg = []
    @classmethod
    def onupdate(cls, func):
        cls.onupdatereg.append(func)

    oninputreg = []
    @classmethod
    def oninput(cls, func):
        cls.oninputreg.append(func)

    onquitreg = []
    @classmethod
    def onquit(cls, func):
        cls.onquitreg.append(func)

    @classmethod
    def use(cls, entry: str, **kwargs):
        if entry == "movement":
            speed = kwargs.get("speed", 5)
            def _movement():
                if tlf.inputs[keys.w]:
                    dirx = math.sin(math.radians(camera.rotation.y))
                    dirz = math.cos(math.radians(camera.rotation.y))
                    camera.position = camera.position - vector3(dirx, 0, dirz) * speed * tlf.delta
                if tlf.inputs[keys.a]:
                    dirx = math.sin(math.radians(camera.rotation.y + 90))
                    dirz = math.cos(math.radians(camera.rotation.y + 90))
                    camera.position = camera.position - vector3(dirx, 0, dirz) * speed * tlf.delta
                if tlf.inputs[keys.d]:
                    dirx = math.sin(math.radians(camera.rotation.y - 90))
                    dirz = math.cos(math.radians(camera.rotation.y - 90))
                    camera.position = camera.position - vector3(dirx, 0, dirz) * speed * tlf.delta
                if tlf.inputs[keys.s]:
                    dirx = math.sin(math.radians(camera.rotation.y + 180))
                    dirz = math.cos(math.radians(camera.rotation.y + 180))
                    camera.position = camera.position - vector3(dirx, 0, dirz) * speed * tlf.delta

            cls.onupdatereg.append(_movement)

game = _game()

class _scene(folder):
    def __init__(self):
        super().__init__(game, "scene")

scene = _scene()