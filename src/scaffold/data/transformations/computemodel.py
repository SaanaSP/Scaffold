from . import translation, xrot, yrot, zrot, scale

def computemodel(position, rotation, size):
    posmatrix = translation(position)
    xrotmatrix = xrot(rotation.x)
    yrotmatrix = yrot(rotation.y)
    zrotmatrix = zrot(rotation.z)
    scalematrix = scale(size)

    return posmatrix @ xrotmatrix @ yrotmatrix @ zrotmatrix @ scalematrix