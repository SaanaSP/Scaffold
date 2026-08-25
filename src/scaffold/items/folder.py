from .item import item

class folder(item):
    def __init__(self, parent: item, name: str="folder"):
        super().__init__(parent, name)
