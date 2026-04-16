from OpenGL.GL import *
from OpenGL.GLUT import *
import random

points = []

for _ in range(100):
    points.append((random.uniform(-1,1), random.uniform(-1,1)))

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glPointSize(4.0)

    glBegin(GL_POINTS)
    for x, y in points:
        glColor3f(random.random(), random.random(), random.random())
        glVertex2f(x, y)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Puntos")
glutDisplayFunc(display)
glutMainLoop()