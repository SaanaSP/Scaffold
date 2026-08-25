from .event import event
from ..data import keys

class inputevent(event):
    def __init__(self, item, time, key):
        super().__init__(item, time)
        self.key = key

    def __str__(self):
        return f"inputevent:\nOccurred at: {self.time}\nKey: {keys[self.key].upper()} ({self.key})"