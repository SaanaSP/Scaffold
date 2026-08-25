import json
from pathlib import Path
import pygame
from pygame.locals import DOUBLEBUF, OPENGL
import sys
from .gl.drawspacetextured import dinit, drawspace
from .tlf import game, scene, tlf
from .lists import assetlist
from .data import vector3
from .events import inputevent
from .camera import camera
from .assets import image

self = sys.modules[__name__]

screenwidth=800
screenheight=600
running=True
sensitivity=0.05
currentinputs=[]

def init():
    loadsettings()
    pygame.init()
    pygame.font.init()
    self.screen = pygame.display.set_mode((self.screenwidth, self.screenheight), DOUBLEBUF | OPENGL)
    self.fonts = pygame.font.get_fonts()
    self.clock = pygame.time.Clock()
    dinit()
    uploadtextures()
    handleonexecute()
    handleonupdate()

def uploadtextures():
    for i in assetlist.values():
        if isinstance(i, image):
            i.upload()

def loadsettings():
    settings = Path(__file__).resolve().parent / "settings.json"

    with open(settings) as file:
        file = json.load(file)

    self.screenwidth, self.screenheight = file["window"]

def handleonexecute():
    for i in game.onstartreg: i()

def handleonupdate():
    while self.running:
        tick = self.clock.tick(144)
        tlf.delta = tick / 1000.0

        mousex, mousey = pygame.mouse.get_pos()

        for pygevent in pygame.event.get():
            if pygevent.type == pygame.QUIT:
                for i in game.onquitreg: i()
                self.running = False
            if pygevent.type == pygame.MOUSEBUTTONDOWN:
                pass
                #add clickdetectors
            if pygevent.type == pygame.KEYDOWN:
                for i in game.oninputreg:
                    event = inputevent(scene, 0, pygevent.key)
                    i(event)

        if pygame.mouse.get_pressed()[2]:
            deltax = mousex - self.lastx
            deltay = mousey - self.lasty

            camera.rotation = vector3(
                max(min(camera.rotation.x - deltay * self.sensitivity, 90), -90),
                camera.rotation.y - deltax * self.sensitivity,
                camera.rotation.z
            )

        self.lastx, self.lasty = mousex, mousey

        tlf.inputs = pygame.key.get_pressed()

        for i in game.onupdatereg:
            i()

        drawspace(camera)
        pygame.display.flip()

    pygame.quit()