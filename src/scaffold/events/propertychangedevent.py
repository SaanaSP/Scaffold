from .event import event

class propertychangedevent(event):
    def __init__(self, item, time, old, new):
        super().__init__(item, time)
        self.old = old
        self.new = new

    def __str__(self):
        return f"propertychangedevent:\nBelongs to: {self.item.name} ({self.item.path})\nOccurred at: {self.time}\nold value: {self.old}\nNew Value: {self.new}"