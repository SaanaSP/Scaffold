#original was just stolen from fuck knows where

vertexshader = """
#version 330 core

layout(location = 0) in vec3 inPos; //this is the relative, unit co-ordinate. like -0.5, 0.5, 0.5
layout(location = 1) in mat4 inModel;
layout(location = 5) in vec4 colour; //the reason this is 5 is because of that mat4 for loop. each 4x4 matrix takes up 4 spots.
layout(location = 6) in vec2 inUV;

out vec4 coltofrag;
out vec2 vUV;

uniform mat4 view;
uniform mat4 proj;

void main()
{
    gl_Position = proj * view * inModel * vec4(inPos, 1.0);
    coltofrag = colour;
    vUV = inUV;
}
"""