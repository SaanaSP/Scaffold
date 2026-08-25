def checkowner(item, parent):
    if item.parent == parent:
        return True
    if item.parent is None or isinstance(item.parent, str):
        return False
    return checkowner(item.parent, parent)