from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 0.0, 0.0)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.0, 0.6)
    glVertex2f(-0.6, -0.6)
    glVertex2f(0.6, -0.6)
    glEnd()

    glFlush()

glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Triangulo")
glutDisplayFunc(display)
glutMainLoop()