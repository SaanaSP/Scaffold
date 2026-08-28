from ..lists import globallist
from ..events import propertychangedevent
from ..gl.drawspacetextured import cuboids

class item:
    def __init__(self, parent: "item", name: str):
        self._name = name
        self._parent = parent
        self._alive = True
        self._callbacks = {}
        self._children = []
        self._id = len(globallist) - 1
        globallist.append(self)
        if isinstance(self.parent, item): self.parent.children.append(self)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise ValueError("name must be a string")
        old = self._name
        self._name = value
        self._onchanged("name", old, value)

    @property
    def parent(self) -> "item":
        return self._parent

    @parent.setter
    def parent(self, value: "item"):
        """if not isinstance(value, item):
            raise ValueError("parent must be an item")"""
        old = self._parent
        if value is not old:
            if isinstance(value, item):
                value._children.append(self)
            if isinstance(old, item):
                old._children.remove(self)
        self._parent = value
        self._onchanged("parent", old, value)

    def __rshift__(self, other):
        self.parent = other

    @property
    def id(self) -> int:
        return self._id

    def getidsafe(self) -> int:
        return globallist.index(self)

    def __del__(self):
        for i in list(self._children):
             i >> self.parent

        globallist[self.getidsafe()] = None

    def getchildren(self) -> list:
        return self._children

    def getchildrensafe(self) -> list:
        return [i for i in globallist if i.parent == self]

    children = property(getchildren)

    def __getattr__(self, name):
        for i in self._children:
            if i.name == name:
                return i
        raise AttributeError(f"\"{self.name}\" object has no attribute \"{name}\"")

    def onchanged(self, prop):
        def decorator(func):
            self._callbacks.setdefault(prop, []).append(func)
            return func
        return decorator

    def _onchanged(self, prop, old, new):
        from ..tlf import game
        if not game._suppressing:
            event = propertychangedevent(self, 0, old, new)
            for i in self._callbacks.get(prop, []):
                try:
                    i(event)
                except:
                    raise TypeError("arguemnt mismatch. onchanged function must take exactly one argument for event")
            return prop

    @property
    def path(self):
        if self.parent is None:
            return self.name
        else:
            return self.parent.path + '.' + self.name