from OpenGL.GL import *
from OpenGL.GLUT import *
from math import cos, sin

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 0.0, 1.0)

    glBegin(GL_LINE_STRIP)
    r = 0.0
    angle = 0.0

    for i in range(200):
        x = r * cos(angle)
        y = r * sin(angle)
        glVertex2f(x, y)

        r += 0.002
        angle += 0.3

    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Espiral")
glutDisplayFunc(display)
glutMainLoop()