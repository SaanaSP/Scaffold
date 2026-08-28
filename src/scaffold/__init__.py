from .engine import init
from .tlf import game, scene
from .items import cuboid, plane, folder
from .assets import image
from .camera import camera
from .data import vector3, vector2, keys
from .events import inputevent, propertychangedevent
from .physics import collision
from .needsaname import suppression

game.start = init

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
           #events
           "inputevent",
           "propertychangedevent",
           #physics
           "collision",
           #needsaname
           "suppression",
           ]