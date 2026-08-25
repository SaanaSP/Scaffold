import numpy as np

scale = lambda size: np.array([
    [size.x, 0, 0, 0],
    [0, size.y, 0, 0],
    [0, 0, size.z, 0],
    [0, 0, 0, 1]
])