fragmentshader = """
#version 330 core

in vec4 coltofrag;
in vec2 vUV;
out vec4 fragcolour;

uniform sampler2D textureloc;
uniform bool hastexture;

void main()
{
    if (hastexture) {
        fragcolour = texture(textureloc, vUV);
    } else {
        fragcolour = coltofrag;
    }
}
"""