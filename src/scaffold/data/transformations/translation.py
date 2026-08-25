import numpy as np

translation = lambda pos: np.array([
    [1, 0, 0, pos.x],
    [0, 1, 0, pos.y],
    [0, 0, 1, pos.z],
    [0, 0, 0, 1]
])