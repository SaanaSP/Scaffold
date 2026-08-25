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
        globallist.append(self)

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
        if not isinstance(value, item):
            raise ValueError("parent must be an item")
        old = self._parent
        if value is not old:
            value._children.append(self)
            old._children.remove(self)
        self._parent = value
        self._onchanged("parent", old, value)


    @property
    def id(self) -> int:
        return globallist.index(self)

    def destroy(self):
        children = self.children
        if children:
            for i in children:
                i.destroy()

        for i, item in enumerate(globallist):
            if item is self:
                globallist[i] = None
                break

    def getchildren(self) -> list:
        return self._children

    def getchildrensafe(self) -> list:
        return [i for i in globallist if i.parent == self]

    children = property(getchildren)

    def __getattr__(self, name):
        for item in globallist:
            if item.parent == self and item.name == name:
                return item
        raise AttributeError(f"\"{self.name}\" object has no attribute \"{name}\"")

    def onchanged(self, prop):
        def decorator(func):
            self._callbacks.setdefault(prop, []).append(func)
            return func
        return decorator

    def _onchanged(self, prop, old, new):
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