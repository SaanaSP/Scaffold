import json
import numpy as np
import math
import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
from pathlib import Path
from .vbos import *
from .shaders import *
from .items import *
from  ..data.transformations import *
from ..data import vector3
from ..lists import globallist
from ..items import cuboid

self = sys.modules[__name__]

settings = Path(__file__).resolve().parent.parent / "settings.json"

with open(settings, "r") as file:
    settings = json.load(file)

screenwidth, screenheight = settings["window"]
fov = settings["fov"]

#GPT wrote the below functions ↓
def compile_shader(source, shader_type):
    shader = glCreateShader(shader_type)
    glShaderSource(shader, source)
    glCompileShader(shader)
    # check for errors
    if not glGetShaderiv(shader, GL_COMPILE_STATUS):
        error = glGetShaderInfoLog(shader).decode()
        raise RuntimeError(f"Shader compile failed: {error}")
    return shader

def create_program(vertex_src, fragment_src):
    vs = compile_shader(vertex_src, GL_VERTEX_SHADER)
    fs = compile_shader(fragment_src, GL_FRAGMENT_SHADER)
    program = glCreateProgram()
    glAttachShader(program, vs)
    glAttachShader(program, fs)
    glLinkProgram(program)
    # check for errors
    if not glGetProgramiv(program, GL_LINK_STATUS):
        error = glGetProgramInfoLog(program).decode()
        raise RuntimeError(f"Linking failed: {error}")
    # we can delete the shaders now
    glDeleteShader(vs)
    glDeleteShader(fs)
    return program

def perspective(fov_deg, aspect, near, far):
    f = 1.0 / math.tan(math.radians(fov_deg) / 2.0)
    a = (far + near) / (near - far)
    b = (2 * far * near) / (near - far)
    return np.array([
        [f/aspect, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, a, b],
        [0, 0, -1, 0]
    ], dtype=np.float32)

def look_at(eye, target, up):
    f = (np.array(target) - np.array(eye))
    f = f / np.linalg.norm(f)
    u = np.array(up)
    s = np.cross(f, u)
    s = s / np.linalg.norm(s)
    u2 = np.cross(s, f)
    m = np.identity(4, dtype=np.float32)
    m[0,0:3] = s
    m[1,0:3] = u2
    m[2,0:3] = -f
    trans = np.identity(4, dtype=np.float32)
    trans[0:3,3] = -np.array(eye)
    return m @ trans

###

proj_mat = perspective(fov, screenwidth/screenheight, 0.1, 100.0)
view_mat = look_at([0,0,0], [0,0,-1], [0,1,0])

def dinit():
    glViewport(0, 0, screenwidth, screenheight)
    glEnable(GL_DEPTH_TEST)
    self.shader = create_program(vertexshader, fragmentshader)
    glUseProgram(self.shader)
    self.viewloc = glGetUniformLocation(self.shader, "view")
    self.projloc = glGetUniformLocation(self.shader, "proj")
    self.hastexture = glGetUniformLocation(self.shader, "hastexture")
    self.textureloc = glGetUniformLocation(self.shader, "textureloc")

    self.cubevao, self.planevao = glGenVertexArrays(2)

    self.modelbuffer, self.cubevbo, self.planevbo, self.colourvbo = glGenBuffers(4)

    #cube
    glBindVertexArray(self.cubevao)
    glBindBuffer(GL_ARRAY_BUFFER, self.modelbuffer)
    #            hook             size       initial data
    glBufferData(GL_ARRAY_BUFFER, 1000 * 64, None, GL_DYNAMIC_DRAW) #dynamic draw is usage hint to get GPU assign

    #may be worth a re-review at a point. too complicated with the obfuscated terms.
    #needed because one 4x4 matrix can't fit in one slot, so must be split into 4 vector4s.
    stride = 64  #64 bytes. each number is 4 bytes. 4·16 = 64. for a 4x4 matrix
    #stride means how far apart each vertex is. allows for uv\

    for i in range(4):
        loc = 1 + i
        glEnableVertexAttribArray(loc)
        # offset in bytes for each vec4 inside the mat4
        glVertexAttribPointer(loc, 4, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(i * 16)) #16 is how big a vector4 is.
        glVertexAttribDivisor(loc, 1)

    glBindBuffer(GL_ARRAY_BUFFER, self.cubevbo)
    glBufferData(GL_ARRAY_BUFFER, cubeVBO.nbytes, cubeVBO, GL_STATIC_DRAW)

    #0 here is telling the VAO that 0 is the vector3 unit position
    glEnableVertexAttribArray(0)  # this just "turns it on"
    #                    id vec3 float  non-nrmlisd stride  start offset
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 5 * 4, ctypes.c_void_p(0)) #5·4 because 5 coords (x y z u v) and each is 4 bytes

    glEnableVertexAttribArray(6)
    glVertexAttribPointer(6, 2, GL_FLOAT, GL_FALSE, 5 * 4, ctypes.c_void_p(3*4)) #3 is x y z

    #colour
    glBindBuffer(GL_ARRAY_BUFFER, self.colourvbo)
    glBufferData(GL_ARRAY_BUFFER, 1000 * 16, None, GL_DYNAMIC_DRAW) #1000·16 because only vector4, not 4x4 matrix

    glEnableVertexAttribArray(5)
    glVertexAttribPointer(5, 4, GL_FLOAT, GL_FALSE, 0, None)
    glVertexAttribDivisor(5, 1)

    #plane
    glBindVertexArray(self.planevao)
    glBindBuffer(GL_ARRAY_BUFFER, self.modelbuffer)
    for i in range(4):
        loc = 1 + i
        glEnableVertexAttribArray(loc)
        # offset in bytes for each vec4 inside the mat4
        glVertexAttribPointer(loc, 4, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(i * 16)) #16 is how big a vector4 is.
        glVertexAttribDivisor(loc, 1)

    glBindBuffer(GL_ARRAY_BUFFER, self.planevbo)
    glBufferData(GL_ARRAY_BUFFER, planeVBO.nbytes, planeVBO, GL_STATIC_DRAW)

    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 5 * 4, ctypes.c_void_p(0))

    glEnableVertexAttribArray(6)
    glVertexAttribPointer(6, 2, GL_FLOAT, GL_FALSE, 5 * 4, ctypes.c_void_p(3*4))

    # colour
    glBindBuffer(GL_ARRAY_BUFFER, self.colourvbo)
    glBufferData(GL_ARRAY_BUFFER, 1000 * 16, None, GL_DYNAMIC_DRAW)  # 1000·16 because only vector4, not 4x4 matrix

    glEnableVertexAttribArray(5)
    glVertexAttribPointer(5, 4, GL_FLOAT, GL_FALSE, 0, None)
    glVertexAttribDivisor(5, 1)

    glBindBuffer(GL_ARRAY_BUFFER, 0)
    glBindVertexArray(0)

    #self.spaceitems = [i for i in globallist if isinstance(i, (cuboid, plane)) and checkparent(i, scene)]
    #self.uiitems = [i for i in globallist if isinstance(i, (textlabel, frame)) and checkparent(i, screenui)]

def drawspace(camera):
    glClearColor(0, 0, 0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    camxrot = xrot(camera.rotation.x)
    camyrot = yrot(camera.rotation.y)
    camzrot = zrot(camera.rotation.z)

    rotation = camzrot @ camyrot @ camxrot
    irotation = rotation.T

    itranslation = translation(vector3(-camera.position.x, -camera.position.y, -camera.position.z))

    cameratransform = irotation @ itranslation

    #sets "view" to cameratransform
    glUniformMatrix4fv(self.viewloc, 1, GL_TRUE, cameratransform)

    #cubes
    #this must be improved
    texturesorted = {}
    for i in cuboids:
        key = i.texture
        texturesorted.setdefault(key, []).append(i)

    glUseProgram(self.shader)
    glUniformMatrix4fv(self.projloc, 1, GL_TRUE, proj_mat)
    glBindVertexArray(self.cubevao)

    for texture, objects in texturesorted.items():
        matrices = []
        for i in objects:
            _translation = translation(i.position)
            _xrot = xrot(i.rotation.x)
            _yrot = yrot(i.rotation.y)
            _zrot = zrot(i.rotation.z)
            _scale = scale(i.size)
            transform = _translation @ _xrot @ _yrot @ _zrot @ _scale
            matrices.append(transform)

        #numpy stores by row, GL by column
        buffer = np.array([m.T for m in matrices], dtype=np.float32)
        colourbuffer = np.array([(i.colour[0], i.colour[1], i.colour[2], 1.0) for i in objects], dtype=np.float32)

        glBindBuffer(GL_ARRAY_BUFFER, self.modelbuffer)
        if buffer.nbytes > glGetBufferParameteriv(GL_ARRAY_BUFFER, GL_BUFFER_SIZE): #doubles storage if overflow. doesn't work
            glBufferData(GL_ARRAY_BUFFER, buffer.nbytes * 2, None, GL_DYNAMIC_DRAW)
        glBufferSubData(GL_ARRAY_BUFFER, 0, buffer.nbytes, buffer)

        glBindBuffer(GL_ARRAY_BUFFER, self.colourvbo)
        if colourbuffer.nbytes > glGetBufferParameteriv(GL_ARRAY_BUFFER, GL_BUFFER_SIZE):
            glBufferData(GL_ARRAY_BUFFER, colourbuffer.nbytes * 2, None, GL_DYNAMIC_DRAW)
        glBufferSubData(GL_ARRAY_BUFFER, 0, colourbuffer.nbytes, colourbuffer)

        glBindBuffer(GL_ARRAY_BUFFER, 0)

        if texture is not None:
            glUniform1i(self.hastexture, True)
            glActiveTexture(GL_TEXTURE0)
            glBindTexture(GL_TEXTURE_2D, texture.textureid)
            glUniform1i(self.textureloc, 0)
        else:
            glUniform1i(self.hastexture, False)
        glDrawArraysInstanced(GL_TRIANGLES, 0, 36, len(matrices))


    #planes
    glBindVertexArray(self.planevao)

    texturesorted = {}
    for i in planes:
        key = i.texture
        texturesorted.setdefault(key, []).append(i)

    for texture, objects in texturesorted.items():
        matrices = []
        for i in objects:
            _translation = translation(i.position)
            _xrot = xrot(i.rotation.x)
            _yrot = yrot(i.rotation.y)
            _zrot = zrot(i.rotation.z)
            _scale = scale(vector3(i.size.x, i.size.y, 0))
            transform = _translation @ _xrot @ _yrot @ _zrot @ _scale
            matrices.append(transform)

        #numpy stores by row, GL by column
        buffer = np.array([m.T for m in matrices], dtype=np.float32)
        colourbuffer = np.array([(i.colour[0], i.colour[1], i.colour[2], 1.0) for i in objects], dtype=np.float32)

        glBindBuffer(GL_ARRAY_BUFFER, self.modelbuffer)
        if buffer.nbytes > glGetBufferParameteriv(GL_ARRAY_BUFFER, GL_BUFFER_SIZE): #doubles storage if overflow. doesn't work
            glBufferData(GL_ARRAY_BUFFER, buffer.nbytes * 2, None, GL_DYNAMIC_DRAW)
        glBufferSubData(GL_ARRAY_BUFFER, 0, buffer.nbytes, buffer)

        glBindBuffer(GL_ARRAY_BUFFER, self.colourvbo)
        if colourbuffer.nbytes > glGetBufferParameteriv(GL_ARRAY_BUFFER, GL_BUFFER_SIZE):
            glBufferData(GL_ARRAY_BUFFER, colourbuffer.nbytes * 2, None, GL_DYNAMIC_DRAW)
        glBufferSubData(GL_ARRAY_BUFFER, 0, colourbuffer.nbytes, colourbuffer)

        glBindBuffer(GL_ARRAY_BUFFER, 0)

        if texture is not None:
            glUniform1i(self.hastexture, True)
            glActiveTexture(GL_TEXTURE0)
            glBindTexture(GL_TEXTURE_2D, texture.textureid)
            glUniform1i(self.textureloc, 0)
        else:
            glUniform1i(self.hastexture, False)
        glDrawArraysInstanced(GL_TRIANGLES, 0, 6, len(matrices))