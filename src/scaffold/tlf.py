import math
import sys
import pygame
from typing import Callable, TypeVar, Any

from .items import item, folder
from .data import vector3, keys
from .camera import camera
from .events import inputevent

"""tlf = sys.modules[__name__]

inputs = []
delta = 0
mousepos = (0, 0)
mousedelta = (0, 0)
mousebuttons = []
sensitivity=0.05
screenwidth = 800
screenheight = 600
fps = 60"""

def buildmovement(speed):
    def _movement():
        if game.inputs[keys.w]:
            dirx = math.sin(math.radians(camera.rotation.y))
            dirz = math.cos(math.radians(camera.rotation.y))
            camera.position = camera.position - vector3(dirx, 0, dirz) * speed * game.delta
        if game.inputs[keys.a]:
            dirx = math.sin(math.radians(camera.rotation.y + 90))
            dirz = math.cos(math.radians(camera.rotation.y + 90))
            camera.position = camera.position - vector3(dirx, 0, dirz) * speed * game.delta
        if game.inputs[keys.d]:
            dirx = math.sin(math.radians(camera.rotation.y - 90))
            dirz = math.cos(math.radians(camera.rotation.y - 90))
            camera.position = camera.position - vector3(dirx, 0, dirz) * speed * game.delta
        if game.inputs[keys.s]:
            dirx = math.sin(math.radians(camera.rotation.y + 180))
            dirz = math.cos(math.radians(camera.rotation.y + 180))
            camera.position = camera.position - vector3(dirx, 0, dirz) * speed * game.delta
    return _movement

def buildlook(hold):
    def _lookhold():
        if game.mousebuttons[2]:
            deltax, deltay = game.mousedelta

            camera.rotation = vector3(
                max(min(camera.rotation.x - deltay * game.sensitivity, 90), -90),
                camera.rotation.y - deltax * game.sensitivity,
                camera.rotation.z
            )

    def _look():
        deltax, deltay = game.mousedelta

        if deltax != 0 and deltay != 0:
            camera.rotation = vector3(
                max(min(camera.rotation.x - deltay * game.sensitivity, 90), -90),
                camera.rotation.y - deltax * game.sensitivity,
                camera.rotation.z
            )
    if hold:
        return _lookhold
    else:
        pygame.mouse.set_visible(False)
        pygame.event.set_grab(True)
        return _look

class _game(item):
    def __init__(self):
        super().__init__(None, "game")
        self._inputs = None
        self._delta = 0
        self._mousebuttons = None
        self._mousedelta = (0, 0)
        self._mousepos = (0, 0)
        self._sensitivity = 0.05
        self._screenwidth = 800
        self._screenheight = 600
        self._fps = 60
        self._suppressing = False

    @property
    def screenwidth(self):
        return self._screenwidth
    @property
    def screenheight(self):
        return self._screenheight

    @property
    def fps(self):
        return self._fps

    @property
    def delta(self):
        return self._delta

    @property
    def inputs(self):
        return self._inputs

    @property
    def mousebuttons(self):
        return self._mousebuttons

    @property
    def mousedelta(self):
        return self._mousedelta

    @property
    def mousepos(self):
        return self._mousepos

    @property
    def sensitivity(self):
        return self._sensitivity

    @sensitivity.setter
    def sensitivity(self, val):
        if val < 0:
            raise ValueError("sensitivity cannot be negative")
        self._sensitivity = val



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
    def use(cls, entry: str, *args, **kwargs) -> None:
        if entry == "movement":
            speed = kwargs.get("speed", 5)
            cls.onupdatereg.append(buildmovement(speed))
        elif entry == "camera":
            if len(args) > 0 and "hold" in args:
                cls.onupdatereg.append(buildlook(True))
            else:
                cls.onupdatereg.append(buildlook(False))

game = _game()

class _scene(folder):
    def __init__(self):
        super().__init__(game, "scene")

scene = _scene()