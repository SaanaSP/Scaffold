!Complete this eventually!


## Heartfelt origin story:
This originally started as me on holiday, bored, with no internet, where I wanted to try drawing a 3D object on a 2D screen.
So I, manually, on paper, worked out my own formulae

Taking half the FOV as θ and the perpendicular distance from the camera as z, doing 2z · tan θ to find how many "units" across the camera sees at that distance, then taking the point's x as a proportion of that (there was no rotation at this time), and doing this for all 8 points and connecting them with pygame.draw.line to build a wireframe box.

Then later in class, I iterated it adding more each time I used it for something

Sadly I've lost the first, but the 2nd (go11) is attached. Eventually I discovered u = x/z, v = y/z, then matrices, where I then packaged it into more of a library, mainly to de-clutter my actual project code.

The first attempts at this were not good. But then by next year I decided to use what I had so far, and for my NEA create a complete version. Which is where I started re-writing ancient parts and properly organising everything and found OpenGL.
