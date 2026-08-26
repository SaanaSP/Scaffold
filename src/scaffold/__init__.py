from .engine import init
from .tlf import game, scene, tlf
from .items import cuboid, plane, folder
from .assets import image
from .camera import camera
from .data import vector3, vector2, keys
from .events import inputevent, propertychangedevent
from .physics import collision

game.start = init
delta = tlf.delta
inputs = tlf.inputs

__all__ = ["game",
           "scene",
           "camera",
           #items
           "cuboid",
           "plane",
           "folder",
           "image",
           #data
           "vector3",
           "vector2",
           "keys",
           "delta",
           "inputs",
           #events
           "inputevent",
           "propertychangedevent",
           #physics
           "collision"
           ]