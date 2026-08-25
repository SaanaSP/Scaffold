from src.scaffold import *

face = image("textures/face.png")

@game.onstart
def _():
    game.use("movement")
    cuboid(scene, position=vector3(0, 0, -5), colour=(1, 1, 1), rotation=vector3(0, 0, 0))
    plane(scene, position=vector3(0, 0, -6), rotation=vector3(0, 0, 90), colour=(1, 1, 1))

@game.oninput
def _(event):
    if event.key == keys.space:
        scene.cuboid.rotation += vector3(45, 0, 0)

game.start()