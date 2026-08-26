!Complete this eventually!


## Heartfelt origin story:
This originally started as me on holiday, bored, with no internet, where I wanted to try drawing a 3D object on a 2D screen.

So I, manually, on paper, worked out my own formulae 😂

Taking half the FOV as θ and the perpendicular distance from the camera as z, doing 2z · tan θ to find how many "units" across the camera sees at that distance, then taking the point's x as a proportion of that (there was no rotation at this time), and doing this for all 8 points and connecting them with pygame.draw.line to build a wireframe box!

While on holiday it got no further than adding camera movement (where anything behind you still drew 😭)

But then in sixth form in computer science, because I was more than comfortable completing the project assignments, I decided to repurpose what I had created and use it to make the assignments in 3D.

Unfortunately I have lost the first, but the 2nd (go11) is attached. It gradually improved through iterations, the first being discovering u = x/z, v = y/z 😂😂 Then matrices (which gave me a head start in further maths), where I then (attempted to) package it into more of a library...mainly to de-clutter my actual project code 😭

The first attempts at this were... not good. But then by my 2nd year of sixth form, I decided to use what I had so far, and for my NEA create a complete version - a 3D game engine library. Which is where I started re-writing ancient parts and properly organising everything, and discovering OpenGL. Where I was first lied to by someone because I was told "it uses the GPU!!" And wrote glBegin(GL_QUADS)... only to still  get 20 frames.
