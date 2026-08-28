import numpy as np
from ..data.transformations import rot

def collision(a, b) -> bool:
    from ..items import cuboid
    if not (isinstance(a, cuboid) or isinstance(b, cuboid)):
        raise TypeError("at least one cuboid must be given")
    if not (hasattr(a, "position") or hasattr(b, "position")):
        raise TypeError("can not test for collision on item without position")
    if isinstance(a, cuboid) and isinstance(b, cuboid):
        return sat(a, b)
    elif isinstance(a, cuboid):
        return point(b, a)
    else:
        return point(a, b)

def point(point, field):
    d = (point.position.np - field.position.np)[:3]
    frot = rot(field.rotation)[:3, :3]
    f1 = frot.dot(np.array([1, 0, 0]))
    f2 = frot.dot(np.array([0, 1, 0]))
    f3 = frot.dot(np.array([0, 0, 1]))

    ex, ey, ez = field.size.x/2, field.size.y/2, field.size.z/2

    x, y, z = d.dot(f1), d.dot(f2), d.dot(f3)

    return abs(x) <= ex and abs(y) <= ey and abs(z) <= ez

def sat(a, b):
    d = (b.position.np - a.position.np)[:3]

    arot = rot(a.rotation)[:3, :3]
    a1 = arot.dot(np.array([1, 0, 0]))
    a2 = arot.dot(np.array([0, 1, 0]))
    a3 = arot.dot(np.array([0, 0, 1]))

    brot = rot(b.rotation)[:3, :3]
    b1 = brot.dot(np.array([1, 0, 0]))
    b2 = brot.dot(np.array([0, 1, 0]))
    b3 = brot.dot(np.array([0, 0, 1]))

    eax, eay, eaz = a.size.x/2, a.size.y/2, a.size.z/2
    ebx, eby, ebz = b.size.x/2, b.size.y/2, b.size.z/2

    L = [a1, a2, a3, b1, b2, b3]# + [np.cross(i, j) for i in (a1, a2, a3) for j in (b1, b2, b3)]
    for i in (a1, a2, a3):
        for j in (b1, b2, b3):
            cross = np.cross(i, j)
            norm = np.linalg.norm(cross)
            if np.linalg.norm(cross) > 1e-8:
                L.append(cross / norm)

    for i in L:
        dist = abs(d.dot(i))
        r1 = abs(a1.dot(i)) * eax + abs(a2.dot(i)) * eay + abs(a3.dot(i)) * eaz
        r2 = abs(b1.dot(i)) * ebx + abs(b2.dot(i)) * eby + abs(b3.dot(i)) * ebz
        if dist > r1 + r2:
            return False
    else:
        return True