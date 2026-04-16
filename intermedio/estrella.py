from OpenGL.GL import *
from OpenGL.GLUT import *
from math import cos, sin, pi

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 1.0, 0.0)

    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(0.0, 0.0)  # centro

    for i in range(11):  # 🔥 cerrar figura
        angle = i * pi / 5
        r = 0.5 if i % 2 == 0 else 0.2
        x = r * cos(angle)
        y = r * sin(angle)
        glVertex2f(x, y)

    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Estrella Mejorada")
glutDisplayFunc(display)
glutMainLoop()