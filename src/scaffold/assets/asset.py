from ..lists import assetlist

class asset:
    def __init__(self, path):
        self.path = path
        assetlist[path] = self