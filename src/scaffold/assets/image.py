from OpenGL.GL import glGenTextures, glBindTexture, glTexImage2D, GL_TEXTURE_2D, GL_RGBA, GL_UNSIGNED_BYTE, glTexParameteri, GL_TEXTURE_MIN_FILTER, GL_NEAREST, GL_TEXTURE_MAG_FILTER

from .asset import asset
import pygame

class image(asset):
    def __init__(self, path):
        super().__init__(path)
        self.pygamesurface = pygame.image.load(path)
        self.texturedata = pygame.image.tostring(self.pygamesurface, "RGBA", 1)
        self.width, self.height = self.pygamesurface.get_rect().size
        self.textureid = None

    def upload(self):
        if self.textureid is not None:
            return
        self.textureid = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, self.textureid)
        #                          mipmap   format                            always 0           0-255
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, self.width, self.height, 0, GL_RGBA, GL_UNSIGNED_BYTE, self.texturedata)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
        del self.texturedata