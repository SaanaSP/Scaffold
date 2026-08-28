import json, inspect
from pathlib import Path
import pygame
from pygame.locals import DOUBLEBUF, OPENGL
import sys
from .gl.drawspacetextured import dinit, drawspace
from .tlf import game, scene
from .lists import assetlist
from .data import vector3
from .events import inputevent
from .camera import camera
from .assets import image
import socket

self = sys.modules[__name__]

running=True
currentinputs=[]

def init():
    loadsettings()
    pygame.init()
    pygame.font.init()
    self.screen = pygame.display.set_mode((game.screenwidth, game.screenheight), DOUBLEBUF | OPENGL)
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

    game._screenwidth, game._screenheight = file["window"]
    game._sensitivity = file["sensitivity"]
    game._fps = file["fps"]

def handleonexecute():
    for i in game.onstartreg: i()

def handleonupdate():
    while self.running:
        tick = self.clock.tick(game.fps)
        game._delta = tick / 1000.0

        game._mousepos = pygame.mouse.get_pos()
        game._mousedelta = pygame.mouse.get_rel()
        game._inputs = pygame.key.get_pressed()
        game._mousebuttons = pygame.mouse.get_pressed()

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

        for i in game.onupdatereg:
            i()

        drawspace(camera)
        pygame.display.flip()

    pygame.quit()