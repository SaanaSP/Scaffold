import numpy as np
import math

xrot = lambda θ: np.array([
    [1, 0, 0, 0],
    [0, math.cos(math.radians(θ)), -math.sin(math.radians(θ)), 0],
    [0, math.sin(math.radians(θ)), math.cos(math.radians(θ)), 0],
    [0, 0, 0, 1]
])

yrot = lambda θ: np.array([
    [math.cos(math.radians(θ)), 0, math.sin(math.radians(θ)), 0],
    [0, 1, 0, 0],
    [-math.sin(math.radians(θ)), 0, math.cos(math.radians(θ)), 0],
    [0, 0, 0, 1]
])

zrot = lambda θ: np.array([
    [math.cos(math.radians(θ)), -math.sin(math.radians(θ)), 0, 0],
    [math.sin(math.radians(θ)), math.cos(math.radians(θ)), 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])

rot = lambda v: xrot(v.x) @ yrot(v.y) @ zrot(v.z)