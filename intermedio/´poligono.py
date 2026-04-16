from OpenGL.GL import *
from OpenGL.GLUT import *
from math import cos, sin, pi

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(0.0, 1.0, 0.0)

    glBegin(GL_POLYGON)
    for i in range(6):
        angle = 2 * pi * i / 6
        x = 0.5 * cos(angle)
        y = 0.5 * sin(angle)
        glVertex2f(x, y)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Hexagono")
glutDisplayFunc(display)
glutMainLoop()