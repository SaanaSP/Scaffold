import numpy as np


def raycast(x, y, sw, sh, proj, view):
    xndc = 2 * x / sw -1
    yndc = 1- (2 * y / sh)

    nearplane = np.array([xndc, yndc, -1, 1])
    farplane = np.array([xndc, yndc, 1, 1])

    iproj = np.linalg.inv(proj)
    iview = np.linalg.inv(view)

    near = iview @ iproj @ nearplane
    far = iview @ iproj @ farplane

    start = near[:3]
    direction = far[:3] - near[:3]
    direction = direction / np.linalg.norm(direction)

    return start, direction